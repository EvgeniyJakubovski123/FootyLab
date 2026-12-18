from uuid import UUID

from footylab.models.team import Team
from footylab.repositories.team_repository_protocol import (
    TeamRepositoryProtocol,
)
from footylab.storage.json_storage import JsonStorage


class TeamService:
    def __init__(
        self,
        repository: TeamRepositoryProtocol,
        storage: JsonStorage[Team] | None = None,
    ):
        self._repository = repository
        self._storage = storage

    def load(self) -> None:
        if self._storage is None:
            return

        teams = self._storage.load()

        for team in teams:
            self._repository.add_team(team)

    def save_teams(self) -> None:
        if self._storage is None:
            return

        teams = self._repository.get_all_teams()
        self._storage.save(teams)

    def add_team(self, team: Team) -> None:
        self._repository.add_team(team)
        self.save_teams()

    def remove_team(self, team_id: UUID) -> bool:
        removed = self._repository.remove_team(team_id)

        if removed:
            self.save_teams()

        return removed

    def get_team_by_id(self, team_id: UUID) -> Team | None:
        return self._repository.get_team_by_id(team_id)

    def get_team_by_name(self, name: str) -> Team | None:
        return self._repository.get_team_by_name(name)

    def get_teams_by_country(self, country: str) -> list[Team]:
        return self._repository.get_teams_by_country(country)

    def get_all_teams(self) -> list[Team]:
        return self._repository.get_all_teams()
