from footylab.models.team import Team
from uuid import UUID


class TeamRepository:
    def __init__(self):
        self._teams: list[Team] = []

    def add_team(self, team: Team) -> None:
        if any(existing.id == team.id for existing in self._teams):
            raise ValueError("Team with the same ID already exists")
        self._teams.append(team)

    def get_all_teams(self) -> list[Team]:
        return self._teams.copy()

    def get_team_by_name(self, name: str) -> Team | None:
        for team in self._teams:
            if team.name.casefold() == name.casefold():
                return team

        return None

    def get_team_by_id(self, team_id: UUID) -> Team | None:
        for team in self._teams:
            if team.id == team_id:
                return team

        return None

    def get_teams_by_country(self, country: str) -> list[Team]:
        return [
            team
            for team in self._teams
            if team.country.casefold() == country.casefold()
        ]

    def remove_team(self, team_id: UUID):
        team = self.get_team_by_id(team_id)

        if team is None:
            return False

        self._teams.remove(team)
        return True
