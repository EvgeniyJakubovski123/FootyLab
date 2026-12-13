from uuid import uuid4, UUID

import pytest

from footylab.models.player import Player


@pytest.fixture
def player():
    return Player(
        name="Harry Kane",
        position="Striker",
        height=188,
        nationality="England",
        age=33,
    )


@pytest.fixture
def team_id():
    return uuid4()


# =========================
# Creation
# =========================


def test_create_player(player):
    assert player.name == "Harry Kane"
    assert player.position == "Striker"
    assert player.height == 188
    assert player.nationality == "England"
    assert player.age == 33


def test_create_player_with_team_id(team_id):
    player = Player(
        name="Harry Kane",
        position="Striker",
        height=188,
        nationality="England",
        age=33,
        team_id=team_id,
    )

    assert player.team_id == team_id


def test_create_player_without_team(player):
    assert player.team_id is None


def test_player_gets_unique_id():
    player1 = Player("Player 1", "Defender", 180, "Germany", 25)
    player2 = Player("Player 2", "Forward", 185, "France", 27)

    assert player1.id != player2.id


# =========================
# Validation
# =========================


@pytest.mark.parametrize(
    "field, value",
    [
        ("name", ""),
        ("name", "   "),
        ("position", ""),
        ("position", "   "),
        ("nationality", ""),
        ("nationality", "   "),
    ],
)
def test_empty_string_fields_raise_error(field, value):
    data = {
        "name": "Test Player",
        "position": "Forward",
        "height": 180,
        "nationality": "Germany",
        "age": 25,
    }

    data[field] = value

    with pytest.raises(ValueError):
        Player(**data)


@pytest.mark.parametrize("height", [0, -1])
def test_invalid_height_raises_error(height):
    with pytest.raises(ValueError):
        Player("Test", "Forward", height, "Germany", 25)


@pytest.mark.parametrize("age", [0, -1])
def test_invalid_age_raises_error(age):
    with pytest.raises(ValueError):
        Player("Test", "Forward", 180, "Germany", age)


@pytest.mark.parametrize("height", ["180", 180.5, True])
def test_invalid_height_type_raises_error(height):
    with pytest.raises(TypeError):
        Player("Test", "Forward", height, "Germany", 25)


@pytest.mark.parametrize("age", ["25", 25.5, True])
def test_invalid_age_type_raises_error(age):
    with pytest.raises(TypeError):
        Player("Test", "Forward", 180, "Germany", age)


def test_invalid_team_id_raises_error():
    with pytest.raises(TypeError):
        Player(
            "Test",
            "Forward",
            180,
            "Germany",
            25,
            team_id="not-a-uuid",
        )


# =========================
# Properties and methods
# =========================


def test_player_strips_whitespace():
    player = Player(
        "  Harry Kane  ",
        "  Striker  ",
        188,
        "  England  ",
        33,
    )

    assert player.name == "Harry Kane"
    assert player.position == "Striker"
    assert player.nationality == "England"


def test_is_nationality(player):
    assert player.is_nationality("england") is True
    assert player.is_nationality("Germany") is False


# =========================
# Equality and hashing
# =========================


def test_players_with_same_id_are_equal():
    player_id = uuid4()

    player1 = Player(
        "Harry Kane",
        "Striker",
        188,
        "England",
        33,
        player_id=player_id,
    )

    player2 = Player(
        "Different Name",
        "Defender",
        180,
        "Germany",
        25,
        player_id=player_id,
    )

    assert player1 == player2


def test_players_with_different_ids_are_not_equal():
    player1 = Player("Player 1", "Forward", 180, "Germany", 25)
    player2 = Player("Player 2", "Defender", 185, "France", 27)

    assert player1 != player2


def test_players_can_be_used_in_set():
    player_id = uuid4()

    player1 = Player(
        "Harry Kane",
        "Striker",
        188,
        "England",
        33,
        player_id=player_id,
    )

    player2 = Player(
        "Different Name",
        "Defender",
        180,
        "Germany",
        25,
        player_id=player_id,
    )

    players = {player1, player2}

    assert len(players) == 1


# =========================
# Serialization
# =========================


def test_to_dict_without_team(player):
    data = player.to_dict()

    assert data["name"] == "Harry Kane"
    assert data["team_id"] is None


def test_to_dict_with_team(team_id):
    player = Player(
        "Harry Kane",
        "Striker",
        188,
        "England",
        33,
        team_id=team_id,
    )

    data = player.to_dict()

    assert data["team_id"] == str(team_id)


def test_get_from_dict_without_team(player):
    data = player.to_dict()

    restored_player = Player.get_from_dict(data)

    assert restored_player == player
    assert restored_player.team_id is None


def test_get_from_dict_with_team(team_id):
    player = Player(
        "Harry Kane",
        "Striker",
        188,
        "England",
        33,
        team_id=team_id,
    )

    restored_player = Player.get_from_dict(player.to_dict())

    assert restored_player.team_id == team_id
    assert restored_player.id == player.id


def test_uuid_is_restored_correctly(team_id):
    player = Player(
        "Harry Kane",
        "Striker",
        188,
        "England",
        33,
        team_id=team_id,
    )

    restored_player = Player.get_from_dict(player.to_dict())

    assert isinstance(restored_player.id, UUID)
    assert isinstance(restored_player.team_id, UUID)
