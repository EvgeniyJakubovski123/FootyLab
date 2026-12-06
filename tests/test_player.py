import pytest
from footylab.models.player import Player
from footylab.repositories.player_repository import PlayerRepository


def test_player_to_dict():
    player = Player(
        name="Lionel Messi",
        position="Forward",
        height=170,
        nationality="Argentina",
        age=39,
        club="Inter Miami",
    )

    data = player.to_dict()

    assert data["name"] == "Lionel Messi"
    assert data["position"] == "Forward"
    assert data["height"] == 170
    assert data["club"] == "Inter Miami"


def test_player_serialization_round_trip():
    original = Player(
        name="Lionel Messi",
        position="Forward",
        height=170,
        nationality="Argentina",
        age=39,
        club="Inter Miami",
    )

    data = original.to_dict()
    restored = Player.get_from_dict(data)

    assert restored.id == original.id
    assert restored.name == original.name
    assert restored.position == original.position
    assert restored.height == original.height
    assert restored.nationality == original.nationality
    assert restored.age == original.age
    assert restored.club == original.club


# def test_player():
#     player = Player(
#         name="Leo Messi",
#         age=40,
#         position="Forward",
#         club="FC Barcelona",
#         nationality="Argentina",
#         height=180,
#     )
#     assert player.name == "Leo Messi"
#     assert player.position == "Forward"
#     assert player.height == 180
#     assert player.nationality == "Argentina"
#     assert player.age == 40
#     assert player.club == "FC Barcelona"
#     assert player.is_nationality("Brazil") == False
#     assert player.is_nationality("Argentina")
#     assert player.if_player_in_club("Fc Barcelona")
#
#
# def test_invalid_age():
#     with pytest.raises(ValueError):
#         Player(
#             name="Cristiano Ronaldo",
#             age=-5,
#             position="Forward",
#             club="Juventus",
#             nationality="Portugal",
#             height=187,
#         )
#
#
# def test_invalid_height():
#     with pytest.raises(ValueError):
#         Player(
#             name="Neymar Jr",
#             age=30,
#             position="Forward",
#             club="Paris Saint-Germain",
#             nationality="Brazil",
#             height=-175,
#         )
#
#
# def test_player_repository():
#     repo = PlayerRepository()
#     player1 = Player(
#         name="Kylian Mbappé",
#         age=23,
#         position="Forward",
#         club="Paris Saint-Germain",
#         nationality="France",
#         height=178,
#     )
#     player2 = Player(
#         name="Virgil van Dijk",
#         age=30,
#         position="Defender",
#         club="Liverpool",
#         nationality="Netherlands",
#         height=193,
#     )
#     repo.add(player1)
#     repo.add(player2)
#     assert len(repo._players) == 2
#     assert repo._players[0].name == "Kylian Mbappé"
#     assert repo._players[1].name == "Virgil van Dijk"
#     assert player1 in repo._players
#
#
# def test_get_players():
#     repo = PlayerRepository()
#     player = Player(
#         name="Sergio Ramos",
#         age=35,
#         position="Defender",
#         club="Paris Saint-Germain",
#         nationality="Spain",
#         height=184,
#     )
#     repo.add(player)
#     assert repo.get_all_players() == [player]
#
#
# def test_get_player_by_name():
#     repo = PlayerRepository()
#     player = Player(
#         name="Sergio Ramos",
#         age=35,
#         position="Defender",
#         club="Paris Saint-Germain",
#         nationality="Spain",
#         height=184,
#     )
#     player2 = Player(
#         name="Cristiano Ronaldo",
#         age=38,
#         position="Forward",
#         club="Al Nassr",
#         nationality="Portugal",
#         height=187,
#     )
#     repo.add(player)
#     repo.add(player2)
#     result = repo.get_player_by_name("Sergio Ramos")
#     assert len(result) == 1
#     assert player in result
#
#
# def test_get_player_by_position():
#     repo = PlayerRepository()
#     player = Player(
#         name="Sergio Ramos",
#         age=35,
#         position="Defender",
#         club="Paris Saint-Germain",
#         nationality="Spain",
#         height=184,
#     )
#     player2 = Player(
#         name="Cristiano Ronaldo",
#         age=38,
#         position="Forward",
#         club="Al Nassr",
#         nationality="Portugal",
#         height=187,
#     )
#     repo.add(player)
#     repo.add(player2)
#     result = repo.get_player_by_position("Forward")
#     assert len(result) == 1
#     assert player2 in result
#     assert player not in result
#
#
# def test_add_player_with_empty_name():
#     repo = PlayerRepository()
#     messi = Player(
#         name="Lionel Messi",
#         age=36,
#         position="Forward",
#         club="Paris Saint-Germain",
#         nationality="Argentina",
#         height=184,
#     )
#     repo.add(messi)
#     with pytest.raises(ValueError):
#         repo.add(messi)
#
#
# def test_players_have_different_ids():
#     player1 = Player("Messi", "Forward", 170, "Argentina", 39)
#     player2 = Player("Ronaldo", "Forward", 187, "Portugal", 41)
#
#     assert player1.id != player2.id
#
#
# def test_players_with_different_ids_are_not_equal():
#     player1 = Player("Messi", "Forward", 170, "Argentina", 39)
#     player2 = Player("Messi", "Forward", 170, "Argentina", 39)
#
#     assert player1 != player2
#
#
# def test_same_player_is_equal_to_itself():
#     player = Player("Messi", "Forward", 170, "Argentina", 39)
#
#     assert player == player
#
#
# def test_player_can_be_added_to_set():
#     player1 = Player("Messi", "Forward", 170, "Argentina", 39)
#     player2 = Player("Ronaldo", "Forward", 187, "Portugal", 41)
#
#     players = {player1, player2}
#
#     assert len(players) == 2
