from __future__ import annotations
from uuid import UUID, uuid4


class Team:
    def __init__(
        self,
        name: str,
        country: str,
        city: str,
        founded_year: int,
        stadium: str,
        team_id: UUID | None = None,
    ):
        if not isinstance(founded_year, int):
            raise TypeError("Founded year must be an integer")

        if founded_year <= 0:
            raise ValueError("Founded year cannot be zero or negative")

        if stadium.strip() == "":
            raise ValueError("Stadium cannot be an empty string")

        if country.strip() == "":
            raise ValueError("Country cannot be an empty string")
        if city.strip() == "":
            raise ValueError("City cannot be an empty string")
        if name.strip() == "":
            raise ValueError("Name cannot be an empty string")

        self._name = name.strip()
        self._country = country.strip()
        self._city = city.strip()
        self._founded_year = founded_year
        self._stadium = stadium.strip()
        self._id = uuid4() if team_id is None else team_id

    @classmethod
    def get_from_dict(cls, data: dict) -> Team:
        team_id = UUID(data["id"]) if "id" in data else None
        return cls(
            name=data["name"],
            country=data["country"],
            city=data["city"],
            founded_year=data["foundedYear"],
            stadium=data["stadium"],
            team_id=team_id,
        )

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def country(self) -> str:
        return self._country

    @property
    def city(self) -> str:
        return self._city

    @property
    def founded_year(self) -> int:
        return self._founded_year

    @property
    def stadium(self) -> str:
        return self._stadium

    def to_dict(self) -> dict:
        return {
            "id": str(self._id),
            "name": self._name,
            "country": self._country,
            "city": self._city,
            "foundedYear": self._founded_year,
            "stadium": self._stadium,
        }

    def __eq__(self, other) -> bool:
        if not isinstance(other, Team):
            return NotImplemented

        return self._id == other._id
