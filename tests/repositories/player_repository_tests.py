import pytest
from uuid import uuid4

from footylab.models.player import Player
from footylab.repositories.player_repository import PlayerRepository


@pytest.fixture
def repository():
    return PlayerRepository()


@pytest.fixture
def team_id():
    return uuid4()


@pytest.fixture
def players(team_id):
    return [
        Player(
            name="Lionel Messi",
            position="Forward",
            height=170,
            nationality="Argentina",
            age=38,
            team_id=team_id,
        ),
        Player(
            name="Cristiano Ronaldo",
            position="Forward",
            height=187,
            nationality="Portugal",
            age=40,
            team_id=team_id,
        ),
        Player(
            name="Virgil van Dijk",
            position="Defender",
            height=193,
            nationality="Netherlands",
            age=34,
        ),
    ]


def test_add_player(repository, players):
    repository.add(players[0])

    assert repository.get_all_players() == [players[0]]


def test_add_duplicate_player_id(repository, players):
    repository.add(players[0])

    duplicate = Player(
        name="Another Player",
        position="Midfielder",
        height=180,
        nationality="Brazil",
        age=25,
        player_id=players[0].id,
    )

    with pytest.raises(ValueError):
        repository.add(duplicate)


def test_get_all_players(repository, players):
    for player in players:
        repository.add(player)

    assert repository.get_all_players() == players


def test_get_all_players_returns_copy(repository, players):
    repository.add(players[0])

    result = repository.get_all_players()
    result.clear()

    assert repository.get_all_players() == [players[0]]


def test_get_player_by_name(repository, players):
    for player in players:
        repository.add(player)

    result = repository.get_player_by_name("lionel messi")

    assert result == [players[0]]


def test_get_player_by_name_not_found(repository):
    assert repository.get_player_by_name("Unknown") == []


def test_get_player_by_position(repository, players):
    for player in players:
        repository.add(player)

    result = repository.get_player_by_position("forward")

    assert result == players[:2]


def test_get_player_by_nationality(repository, players):
    for player in players:
        repository.add(player)

    result = repository.get_player_by_nationality("argentina")

    assert result == [players[0]]


def test_get_player_by_id(repository, players):
    repository.add(players[0])

    result = repository.get_player_by_id(players[0].id)

    assert result == players[0]


def test_get_player_by_id_not_found(repository):
    assert repository.get_player_by_id(uuid4()) is None


def test_get_players_by_team(repository, players, team_id):
    for player in players:
        repository.add(player)

    result = repository.get_players_by_team(team_id)

    assert result == players[:2]


def test_get_players_by_team_not_found(repository):
    assert repository.get_players_by_team(uuid4()) == []


def test_remove_player(repository, players):
    repository.add(players[0])

    result = repository.remove(players[0].id)

    assert result is True
    assert repository.get_all_players() == []


def test_remove_nonexistent_player(repository):
    result = repository.remove(uuid4())

    assert result is False
