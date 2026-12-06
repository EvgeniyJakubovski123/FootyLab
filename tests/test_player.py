from footylab.models.player import Player


def test_player():
    player = Player(
        name="Leo Messi",
        age=40,
        position="Forward",
        club="FC Barcelona",
        nationality="Argentina",
        height=180,
    )
    assert player._name == "Leo Messi"
