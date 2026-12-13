from uuid import uuid4

import pytest

from footylab.models.team import Team
from footylab.repositories.team_repository import TeamRepository
from footylab.services.team_service import TeamService
from footylab.storage.json_storage import JsonStorage


@pytest.fixture
def service(tmp_path):
    repository = TeamRepository()
    storage = JsonStorage[Team](tmp_path / "teams.json", Team)

    return TeamService(repository, storage)


@pytest.fixture
def bayern():
    return Team(
        name="Bayern Munich",
        country="Germany",
        city="Munich",
        founded_year=1900,
        stadium="Allianz Arena",
    )


def test_add_team(service, bayern):
    service.add_team(bayern)

    assert service.get_all_teams() == [bayern]


def test_add_team_saves_to_json(service, bayern, tmp_path):
    service.add_team(bayern)

    loaded_teams = JsonStorage[Team](tmp_path / "teams.json", Team).load()

    assert loaded_teams == [bayern]


def test_get_team_by_id(service, bayern):
    service.add_team(bayern)

    assert service.get_team_by_id(bayern.id) == bayern


def test_get_team_by_name(service, bayern):
    service.add_team(bayern)

    assert service.get_team_by_name("bayern munich") == bayern


def test_get_teams_by_country(service, bayern):
    service.add_team(bayern)

    assert service.get_teams_by_country("Germany") == [bayern]


def test_remove_team(service, bayern):
    service.add_team(bayern)

    result = service.remove_team(bayern.id)

    assert result is True
    assert service.get_all_teams() == []


def test_remove_team_saves_to_json(service, bayern, tmp_path):
    service.add_team(bayern)

    service.remove_team(bayern.id)

    loaded_teams = JsonStorage[Team](tmp_path / "teams.json", Team).load()

    assert loaded_teams == []


def test_remove_nonexistent_team(service):
    result = service.remove_team(uuid4())

    assert result is False


def test_load_teams_from_json(service, bayern, tmp_path):
    storage = JsonStorage[Team](tmp_path / "teams.json", Team)
    storage.save([bayern])

    service.load()

    assert service.get_all_teams() == [bayern]


def test_load_empty_storage(service):
    service.load()

    assert service.get_all_teams() == []
