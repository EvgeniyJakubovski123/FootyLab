from dataclasses import replace
from datetime import date
from uuid import UUID

from footylab.models.match import Card, CardType, Goal, Match, MatchStatus
from footylab.services.player_service import PlayerService
from footylab.services.team_service import TeamService
from footylab.storage.json_storage import JsonStorage


class MatchService:
    def __init__(
        self,
        players: PlayerService,
        teams: TeamService,
        storage: JsonStorage[Match],
    ):
        self._players = players
        self._teams = teams
        self._storage = storage

        self._matches = {match.id: match for match in storage.load()}

    def get(self, match_id: UUID) -> Match:
        if match_id not in self._matches:
            raise ValueError("Match not found")

        return self._matches[match_id]

    def get_all(self) -> list[Match]:
        return list(self._matches.values())

    def _save(self, match: Match) -> Match:
        updated = self._matches | {match.id: match}

        self._storage.save(list(updated.values()))
        self._matches = updated

        return match

    def schedule(
        self,
        home_id: UUID,
        away_id: UUID,
        match_date: date,
    ) -> Match:
        for team_id in (home_id, away_id):
            if self._teams.get_team_by_id(team_id) is None:
                raise ValueError("Team not found")

        match = Match(
            home_id=home_id,
            away_id=away_id,
            match_date=match_date,
        )

        return self._save(match)

    def start(self, match_id: UUID) -> Match:
        match = self.get(match_id)

        if match.status != MatchStatus.SCHEDULED:
            raise ValueError("Match already started")

        players = self._players.get_all_players()

        home_players = tuple(
            player.id for player in players if player.team_id == match.home_id
        )

        away_players = tuple(
            player.id for player in players if player.team_id == match.away_id
        )

        updated_match = replace(
            match,
            status=MatchStatus.LIVE,
            home_players=home_players,
            away_players=away_players,
        )

        return self._save(updated_match)

    def _live(self, match_id: UUID) -> Match:
        match = self.get(match_id)

        if match.status != MatchStatus.LIVE:
            raise ValueError("Match is not live")

        return match

    def goal(
        self,
        match_id: UUID,
        minute: int,
        player_id: UUID,
        assist_id: UUID | None = None,
    ) -> Match:
        match = self._live(match_id)

        event = Goal(
            minute=minute,
            player_id=player_id,
            assist_id=assist_id,
        )

        updated_match = replace(
            match,
            events=match.events + (event,),
        )

        return self._save(updated_match)

    def card(
        self,
        match_id: UUID,
        minute: int,
        player_id: UUID,
        color: CardType,
    ) -> Match:
        match = self._live(match_id)

        event = Card(
            minute=minute,
            player_id=player_id,
            color=color,
        )

        updated_match = replace(
            match,
            events=match.events + (event,),
        )

        return self._save(updated_match)

    def finish(self, match_id: UUID) -> Match:
        match = self._live(match_id)

        updated_match = replace(
            match,
            status=MatchStatus.FINISHED,
        )

        return self._save(updated_match)
