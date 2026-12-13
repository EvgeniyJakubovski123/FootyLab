from footylab.repositories.team_repository import TeamRepository
from footylab.storage.json_storage import JsonStorage
from footylab.models.team import Team
from uuid import UUID, uuid4


class TeamService:
    def __init__(self, repository: TeamRepository, storage: JsonStorage[Team]):
        self._repository = repository
        self._storage = storage

    def load(self) -> None:
        data = self._storage.load()
        for team in data:
            self._repository.add_team(team)

    def save_teams(self):
        data = self._repository.get_all_teams()
        self._storage.save(data)

    def add_team(self, team: Team) -> None:
        self._repository.add_team(team)
        self.save_teams()

    def remove_team(self, team_id: UUID) -> bool:
        removed = self._repository.remove_team(team_id)

        if removed:
            self.save_teams()

        return removed

    def get_team_by_id(self, team_id: UUID):
        return self._repository.get_team_by_id(team_id)

    def get_team_by_name(self, name: str):
        return self._repository.get_team_by_name(name)

    def get_teams_by_country(self, country):
        return self._repository.get_teams_by_country(country)

    def get_all_teams(self):
        return self._repository.get_all_teams()
