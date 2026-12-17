from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import StrEnum
from uuid import UUID, uuid4


class MatchStatus(StrEnum):
    SCHEDULED = "scheduled"
    LIVE = "live"
    FINISHED = "finished"


class CardType(StrEnum):
    YELLOW = "yellow"
    RED = "red"


@dataclass(frozen=True)
class Goal:
    minute: int
    player_id: UUID
    assist_id: UUID | None = None


@dataclass(frozen=True)
class Card:
    minute: int
    player_id: UUID
    color: CardType


@dataclass(frozen=True)
class Match:
    home_id: UUID
    away_id: UUID
    match_date: date
    id: UUID = field(default_factory=uuid4)
    status: MatchStatus = MatchStatus.SCHEDULED
    home_players: tuple[UUID, ...] = ()
    away_players: tuple[UUID, ...] = ()
    events: tuple[Goal | Card, ...] = ()

    def __post_init__(self):
        if self.home_id == self.away_id:
            raise ValueError("Teams must differ")

        if type(self.match_date) is not date:
            raise TypeError("Expected a date")

        if set(self.home_players) & set(self.away_players):
            raise ValueError("Player belongs to both teams")

        if self.status == MatchStatus.SCHEDULED and self.events:
            raise ValueError("Scheduled matches cannot have events")

        last = 0
        yellows = set()
        dismissed = set()

        for event in self.events:
            if type(event.minute) is not int or not 1 <= event.minute <= 130:
                raise ValueError("Invalid minute")

            if event.minute < last:
                raise ValueError("Events must be chronological")

            last = event.minute
            player = event.player_id

            squad = (
                self.home_players if player in self.home_players else self.away_players
            )

            if player not in squad or player in dismissed:
                raise ValueError("Player is unavailable")

            if isinstance(event, Goal):
                assist = event.assist_id

                if assist is not None and (
                    assist == player or assist not in squad or assist in dismissed
                ):
                    raise ValueError("Invalid assist")

            elif isinstance(event, Card) and isinstance(event.color, CardType):
                if event.color == CardType.RED or player in yellows:
                    dismissed.add(player)
                else:
                    yellows.add(player)

            else:
                raise ValueError("Invalid event")

    @property
    def score(self) -> tuple[int, int]:
        goals = [event for event in self.events if isinstance(event, Goal)]

        home = sum(goal.player_id in self.home_players for goal in goals)

        away = len(goals) - home

        return home, away

    def to_dict(self) -> dict:
        events = []

        for event in self.events:
            item = {
                "minute": event.minute,
                "player_id": str(event.player_id),
            }

            if isinstance(event, Goal):
                item.update(
                    kind="goal",
                    assist_id=(
                        str(event.assist_id) if event.assist_id is not None else None
                    ),
                )
            else:
                item.update(
                    kind="card",
                    color=event.color.value,
                )

            events.append(item)

        return {
            "id": str(self.id),
            "home_id": str(self.home_id),
            "away_id": str(self.away_id),
            "match_date": self.match_date.isoformat(),
            "status": self.status.value,
            "home_players": list(map(str, self.home_players)),
            "away_players": list(map(str, self.away_players)),
            "events": events,
        }

    @classmethod
    def get_from_dict(cls, data: dict) -> Match:
        events = []

        for item in data["events"]:
            minute = item["minute"]
            player = UUID(item["player_id"])

            if item["kind"] == "goal":
                assist = item["assist_id"]

                events.append(
                    Goal(
                        minute,
                        player,
                        UUID(assist) if assist else None,
                    )
                )

            elif item["kind"] == "card":
                events.append(
                    Card(
                        minute,
                        player,
                        CardType(item["color"]),
                    )
                )

            else:
                raise ValueError("Unknown event")

        return cls(
            home_id=UUID(data["home_id"]),
            away_id=UUID(data["away_id"]),
            match_date=date.fromisoformat(data["match_date"]),
            id=UUID(data["id"]),
            status=MatchStatus(data["status"]),
            home_players=tuple(map(UUID, data["home_players"])),
            away_players=tuple(map(UUID, data["away_players"])),
            events=tuple(events),
        )
