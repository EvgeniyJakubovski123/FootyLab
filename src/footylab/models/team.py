from __future__ import annotations

from uuid import UUID, uuid4


class Team:
    def __init__(
        self,
        name: str,
        country: str,
        city: str | None,
        founded_year: int | None,
        stadium: str | None,
        team_id: UUID | None = None,
        external_id: int | None = None,
    ):
        if not name.strip():
            raise ValueError("Name cannot be empty")

        if not country.strip():
            raise ValueError("Country cannot be empty")

        if city is not None and not city.strip():
            raise ValueError("City cannot be empty")

        if stadium is not None and not stadium.strip():
            raise ValueError("Stadium cannot be empty")

        if founded_year is not None:
            if type(founded_year) is not int:
                raise TypeError("Founded year must be an integer")

            if founded_year <= 0:
                raise ValueError("Founded year must be positive")

        if external_id is not None:
            if type(external_id) is not int:
                raise TypeError("External ID must be an integer")

            if external_id <= 0:
                raise ValueError("External ID must be positive")

        self._id = uuid4() if team_id is None else team_id
        self._external_id = external_id
        self._name = name.strip()
        self._country = country.strip()
        self._city = city.strip() if city is not None else None
        self._founded_year = founded_year
        self._stadium = stadium.strip() if stadium is not None else None

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def external_id(self) -> int | None:
        return self._external_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def country(self) -> str:
        return self._country

    @property
    def city(self) -> str | None:
        return self._city

    @property
    def founded_year(self) -> int | None:
        return self._founded_year

    @property
    def stadium(self) -> str | None:
        return self._stadium

    def to_dict(self) -> dict:
        return {
            "id": str(self.id),
            "external_id": self.external_id,
            "name": self.name,
            "country": self.country,
            "city": self.city,
            "founded_year": self.founded_year,
            "stadium": self.stadium,
        }

    @classmethod
    def get_from_dict(cls, data: dict) -> Team:
        return cls(
            team_id=UUID(data["id"]) if data.get("id") else None,
            external_id=data.get("external_id"),
            name=data["name"],
            country=data["country"],
            city=data.get("city"),
            founded_year=data.get("founded_year"),
            stadium=data.get("stadium"),
        )

    def __eq__(self, other) -> bool:
        if not isinstance(other, Team):
            return NotImplemented

        return self.id == other.id
