from footylab.models.player import Player


class PlayerRepository:
    def __init__(self):
        self._players: List[Player] = []

    def add(self, player: Player):
        if any(existing._id == player.id for existing in self._players):
            raise ValueError("Player with the same ID already exists")
        self._players.append(player)

    def get_all_players(self) -> list[Player]:
        return self._players.copy()

    def get_player_by_name(self, name: str) -> Player:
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

    def remove(self, player: Player) -> None:
        if any(existing._id == player.id for existing in self._players):
            self._players.remove(player)
        else:
            raise ValueError("Player not found")
