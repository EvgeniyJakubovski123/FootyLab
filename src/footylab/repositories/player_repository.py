from uuid import UUID

from footylab.models.player import Player


class PlayerRepository:
    def __init__(self):
        self._players: list[Player] = []

    def add(self, player: Player) -> None:
        if any(existing.id == player.id for existing in self._players):
            raise ValueError("Player with the same ID already exists")

        self._players.append(player)

    def get_all_players(self) -> list[Player]:
        return self._players.copy()

    def get_player_by_name(self, name: str) -> list[Player]:
        return [
            player
            for player in self._players
            if player.name.casefold() == name.casefold()
        ]

    def get_player_by_position(self, position: str) -> list[Player]:
        return [
            player
            for player in self._players
            if player.position.casefold() == position.casefold()
        ]

    def get_player_by_nationality(self, nationality: str) -> list[Player]:
        return [
            player
            for player in self._players
            if player.nationality.casefold() == nationality.casefold()
        ]

    def get_player_by_id(self, player_id: UUID) -> Player | None:
        for player in self._players:
            if player.id == player_id:
                return player

        return None

    def get_players_by_team(self, team_id: UUID) -> list[Player]:
        return [player for player in self._players if player.team_id == team_id]

    def remove(self, player_id: UUID) -> bool:
        for player in self._players:
            if player.id == player_id:
                self._players.remove(player)
                return True

        return False
