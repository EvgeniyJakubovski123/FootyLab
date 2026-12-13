import pytest

from footylab.models.team import Team

# class Team:
#     def __init__(
#         self,
#         name: str,
#         country: str,
#         city: str,
#         founded_year: int,
#         stadium: str,
#         team_id: UUID | None = None,
#     ):


import pytest
from uuid import UUID

from footylab.models.team import Team


def test_team_creation():
    team = Team(
        name="Fc Barcelona",
        country="Spain",
        city="Barcelona",
        founded_year=1899,
        stadium="Camp Nou",
    )

    assert team._name == "Fc Barcelona"
    assert team._country == "Spain"
    assert team._city == "Barcelona"
    assert team._founded_year == 1899
    assert team._stadium == "Camp Nou"
    assert isinstance(team._team_id, UUID)


def test_team_generates_unique_uuids():
    team1 = Team("Barcelona", "Spain", "Barcelona", 1899, "Camp Nou")
    team2 = Team("Real Madrid", "Spain", "Madrid", 1902, "Santiago Bernabeu")

    assert team1._team_id != team2._team_id


def test_empty_name():
    with pytest.raises(ValueError):
        Team("", "Spain", "Barcelona", 1899, "Camp Nou")


def test_empty_country():
    with pytest.raises(ValueError):
        Team("Barcelona", "", "Barcelona", 1899, "Camp Nou")


def test_empty_city():
    with pytest.raises(ValueError):
        Team("Barcelona", "Spain", "", 1899, "Camp Nou")


def test_empty_stadium():
    with pytest.raises(ValueError):
        Team("Barcelona", "Spain", "Barcelona", 1899, "")


def test_invalid_founded_year():
    with pytest.raises(ValueError):
        Team("Barcelona", "Spain", "Barcelona", -10, "Camp Nou")


def test_founded_year_must_be_integer():
    with pytest.raises(TypeError):
        Team("Barcelona", "Spain", "Barcelona", 1899.5, "Camp Nou")


def test_team_strips_whitespace():
    team = Team(
        "  Barcelona  ",
        "  Spain  ",
        "  Barcelona  ",
        1899,
        "  Camp Nou  ",
    )

    assert team._name == "Barcelona"
    assert team._country == "Spain"
    assert team._city == "Barcelona"
    assert team._stadium == "Camp Nou"


def test_team_to_dict():
    team = Team("Barcelona", "Spain", "Barcelona", 1899, "Camp Nou")

    data = team.to_dict()

    assert data["name"] == "Barcelona"
    assert data["country"] == "Spain"
    assert data["city"] == "Barcelona"
    assert data["foundedYear"] == 1899
    assert data["stadium"] == "Camp Nou"
    assert isinstance(data["id"], str)


def test_team_from_dict():
    data = {
        "id": "12345678-1234-5678-1234-567812345678",
        "name": "Barcelona",
        "country": "Spain",
        "city": "Barcelona",
        "foundedYear": 1899,
        "stadium": "Camp Nou",
    }

    team = Team.from_dict(data)

    assert team._name == "Barcelona"
    assert team._country == "Spain"
    assert team._city == "Barcelona"
    assert team._founded_year == 1899
    assert team._stadium == "Camp Nou"
    assert str(team._team_id) == data["id"]


def test_team_serialization_roundtrip():
    original_team = Team(
        "Barcelona",
        "Spain",
        "Barcelona",
        1899,
        "Camp Nou",
    )

    data = original_team.to_dict()
    restored_team = Team.from_dict(data)

    assert restored_team.to_dict() == original_team.to_dict()
