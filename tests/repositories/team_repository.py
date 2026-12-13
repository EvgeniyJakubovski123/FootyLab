import pytest
from uuid import UUID

from footylab.models.team import Team
from footylab.repositories.team_repository import TeamRepository


@pytest.fixture
def repository():
    return TeamRepository()


@pytest.fixture
def barcelona():
    return Team("Barcelona", "Spain", "Barcelona", 1899, "Camp Nou")


@pytest.fixture
def real_madrid():
    return Team("Real Madrid", "Spain", "Madrid", 1902, "Santiago Bernabeu")


def test_add_team(repository, barcelona):
    repository.add_team(barcelona)

    assert len(repository.get_all_teams()) == 1


def test_add_duplicate_team(repository, barcelona):
    repository.add_team(barcelona)

    with pytest.raises(ValueError):
        repository.add_team(barcelona)


def test_get_all_teams_returns_copy(repository, barcelona):
    repository.add_team(barcelona)

    teams = repository.get_all_teams()
    teams.clear()

    assert len(repository.get_all_teams()) == 1


def test_get_team_by_name(repository, barcelona):
    repository.add_team(barcelona)

    result = repository.get_team_by_name("barcelona")

    assert result is barcelona


def test_get_team_by_name_not_found(repository):
    assert repository.get_team_by_name("Chelsea") is None


def test_get_team_by_id(repository, barcelona):
    repository.add_team(barcelona)

    result = repository.get_team_by_id(barcelona.id)

    assert result is barcelona


def test_get_team_by_id_not_found(repository):
    random_id = UUID("12345678-1234-5678-1234-567812345678")

    assert repository.get_team_by_id(random_id) is None


def test_get_teams_by_country(repository, barcelona, real_madrid):
    repository.add_team(barcelona)
    repository.add_team(real_madrid)

    result = repository.get_teams_by_country("spain")

    assert len(result) == 2


def test_remove_team(repository, barcelona):
    repository.add_team(barcelona)

    repository.remove_team(barcelona.id)

    assert repository.get_all_teams() == []


def test_remove_nonexistent_team(repository):
    random_id = UUID("12345678-1234-5678-1234-567812345678")

    with pytest.raises(ValueError):
        repository.remove_team(random_id)
