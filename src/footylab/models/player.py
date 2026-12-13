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
        team_id: UUID | None = None,
        player_id: UUID | None = None,
    ):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        if not position.strip():
            raise ValueError("Position cannot be empty")

        if not isinstance(height, int) or isinstance(height, bool):
            raise TypeError("Height must be an integer")

        if height <= 0:
            raise ValueError("Height cannot be zero or negative")

        if not nationality.strip():
            raise ValueError("Nationality cannot be empty")

        if not isinstance(age, int) or isinstance(age, bool):
            raise TypeError("Age must be an integer")

        if age <= 0:
            raise ValueError("Age cannot be zero or negative")

        if team_id is not None and not isinstance(team_id, UUID):
            raise TypeError("team_id must be a UUID or None")

        if player_id is not None and not isinstance(player_id, UUID):
            raise TypeError("player_id must be a UUID or None")

        self._id: UUID = player_id if player_id is not None else uuid4()
        self._name = name.strip()
        self._position = position.strip()
        self._height = height
        self._nationality = nationality.strip()
        self._age = age
        self._team_id = team_id

    @classmethod
    def get_from_dict(cls, data: dict) -> Player:
        player_id = UUID(data["id"]) if data.get("id") else None

        team_id = UUID(data["team_id"]) if data.get("team_id") else None

        return cls(
            name=data["name"],
            position=data["position"],
            height=data["height"],
            nationality=data["nationality"],
            age=data["age"],
            team_id=team_id,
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
    def team_id(self) -> UUID | None:
        return self._team_id

    def is_nationality(self, nationality: str) -> bool:
        return self._nationality.casefold() == nationality.casefold()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Player):
            return NotImplemented

        return self._id == other._id

    def __hash__(self) -> int:
        return hash(self._id)

    def to_dict(self) -> dict:
        return {
            "id": str(self._id),
            "name": self._name,
            "position": self._position,
            "height": self._height,
            "nationality": self._nationality,
            "age": self._age,
            "team_id": str(self._team_id) if self._team_id is not None else None,
        }

    def change_team(self, team_id: UUID | None) -> None:
        if team_id is not None and not isinstance(team_id, UUID):
            raise TypeError("team_id must be a UUID or None")

        if self._team_id == team_id:
            raise ValueError("Player already has this team assignment")

        self._team_id = team_id
