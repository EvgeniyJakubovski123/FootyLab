import json
from pathlib import Path

from footylab.models.player import Player


class JsonStorage:
    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def save(self, players: list[Player]) -> None:
        data = [player.to_dict() for player in players]
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def load(self) -> list[Player]:
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r") as f:
            data = json.load(f)
        return [Player.get_from_dict(player_data) for player_data in data]
