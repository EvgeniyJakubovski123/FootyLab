from __future__ import annotations
from uuid import UUID, uuid4


class Player:
    def __init__(
        self,
        name: str,
        position: str,
        height: int,
        nationality: str,
        age: int,
        club: str | None = None,
        player_id: UUID | None = None,
    ):
        if name.strip() == "":
            raise ValueError("Name cannot be empty")
        if position.strip() == "":
            raise ValueError("Position cannot be empty")
        if height <= 0:
            raise ValueError("Height cannot be zero or negative")
        if nationality.strip() == "":
            raise ValueError("Nationality cannot be empty")
        if age <= 0:
            raise ValueError("Age cannot be zero or negative")
        self._id: UUID = uuid4() if player_id is None else player_id
        self._name = name.strip()
        self._position = position.strip()
        self._height = height
        self._nationality = nationality.strip()
        self._age = age
        self._club = club.strip() if club else None

    @classmethod
    def get_from_dict(cls, data: dict) -> Player:
        player_id = UUID(data["id"]) if "id" in data else None
        return cls(
            name=data["name"],
            position=data["position"],
            height=data["height"],
            nationality=data["nationality"],
            age=data["age"],
            club=data.get("club"),
            player_id=player_id,
        )

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def position(self) -> str:
        return self._position

    @property
    def height(self) -> int:
        return self._height

    @property
    def nationality(self) -> str:
        return self._nationality

    @property
    def age(self) -> int:
        return self._age

    @property
    def club(self) -> str | None:
        return self._club

    def get_name(self) -> str:
        return self._name

    def if_player_in_club(self, club_name: str) -> bool:
        if self._club is None:
            return False
        return self._club.casefold() == club_name.casefold()

    def is_nationality(self, nationality: str) -> bool:
        return self._nationality.casefold() == nationality.casefold()

    def __eq__(self, other):
        if not isinstance(other, Player):
            return NotImplemented
        return self._id == other._id

    def __hash__(self):
        return hash(self._id)

    def to_dict(self) -> dict:
        return {
            "id": str(self._id),
            "name": self._name,
            "position": self._position,
            "height": self._height,
            "nationality": self._nationality,
            "age": self._age,
            "club": self._club,
        }
