from dataclasses import dataclass
from uuid import UUID

from footylab.models.match import Goal, Card, CardType, MatchStatus
from footylab.services.match_service import MatchService


@dataclass
class PlayerStatistics:
    goals: int = 0
    assists: int = 0
    yellow_cards: int = 0
    red_cards: int = 0

    @property
    def goal_contributions(self):
        return self.goals + self.assists


@dataclass
class TeamStatistics:
    matches_played: int = 0
    wins: int = 0
    draws: int = 0
    losses: int = 0
    goals_scored: int = 0
    goals_conceded: int = 0

    @property
    def goal_difference(self):
        return self.goals_scored - self.goals_conceded

    @property
    def points(self):
        return self.wins * 3 + self.draws


class StatisticsService:
    def __init__(self, match_service: MatchService):
        self._match_service = match_service

    def get_player_statistics(self, player_id: UUID) -> PlayerStatistics:
        stats = PlayerStatistics()

        for match in self._match_service.get_all():
            if match.status != MatchStatus.FINISHED:
                continue

            for event in match.events:
                if isinstance(event, Goal):
                    if event.player_id == player_id:
                        stats.goals += 1

                    if event.assist_id == player_id:
                        stats.assists += 1

                elif isinstance(event, Card):
                    if event.player_id == player_id:
                        if event.color == CardType.YELLOW:
                            stats.yellow_cards += 1
                        else:
                            stats.red_cards += 1

        return stats

    def get_team_statistics(self, team_id: UUID) -> TeamStatistics:
        stats = TeamStatistics()

        for match in self._match_service.get_all():
            if match.status != MatchStatus.FINISHED:
                continue

            if team_id not in (match.home_id, match.away_id):
                continue

            home_score, away_score = match.score

            if team_id == match.home_id:
                scored, conceded = home_score, away_score
            else:
                scored, conceded = away_score, home_score

            stats.matches_played += 1
            stats.goals_scored += scored
            stats.goals_conceded += conceded

            if scored > conceded:
                stats.wins += 1
            elif scored == conceded:
                stats.draws += 1
            else:
                stats.losses += 1

        return stats
