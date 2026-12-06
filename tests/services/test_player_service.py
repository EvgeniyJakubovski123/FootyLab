from footylab.models.player import Player
from footylab.repositories.player_repository import PlayerRepository
from footylab.services.player_service import PlayerService
from footylab.storage.json_storage import JsonStorage
import pytest


def test_add_player_persists_player(tmp_path):
    file_path = tmp_path / "players.json"
    repository = PlayerRepository()
    storage = JsonStorage(file_path)
    player_service = PlayerService(repository, storage)
    messi = Player(
        name="Lionel Messi",
        position="Forward",
        height=170,
        nationality="Argentina",
        age=39,
        club="Inter Miami",
    )
    player_service.add_player(messi)
    assert player_service.get_player_by_name("Lionel Messi") == [messi]
    # Проверяем, что игрок сохранился в JSON
    new_storage = JsonStorage(file_path)
    loaded_players = new_storage.load()

    assert len(loaded_players) == 1
    assert loaded_players[0].id == messi.id
    assert loaded_players[0].name == "Lionel Messi"
    assert loaded_players[0].club == "Inter Miami"
