from footylab.repositories.player_repository import PlayerRepository
from footylab.storage.json_storage import JsonStorage
from footylab.models.player import Player
from uuid import UUID


class PlayerService:
    def __init__(self, repository: PlayerRepository, storage: JsonStorage[Player]):
        self.repository = repository
        self.storage = storage

    def load(self) -> None:
        data = self.storage.load()
        for player in data:
            self.repository.add(player)

    def save_players(self) -> None:
        players = self.repository.get_all_players()
        self.storage.save(players)

    def add_player(self, player: Player) -> None:
        self.repository.add(player)
        self.save_players()

    def remove_player(self, player_id: UUID) -> bool:
        removed = self.repository.remove(player_id)
        if removed:
            self.save_players()
        return removed

    def get_player_by_id(self, player_id: UUID) -> Player | None:
        return self.repository.get_player_by_id(player_id)

    def get_player_by_name(self, name: str) -> list[Player]:
        return self.repository.get_player_by_name(name)

    def get_player_by_position(self, position: str) -> list[Player]:
        return self.repository.get_player_by_position(position)

    def get_players_by_team(self, team_id: UUID) -> list[Player]:
        return self.repository.get_players_by_team(team_id)

    def get_player_by_nationality(self, nationality: str) -> list[Player]:
        return self.repository.get_player_by_nationality(nationality)

    def get_all_players(self) -> list[Player]:
        return self.repository.get_all_players()
