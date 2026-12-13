from __future__ import annotations

from datetime import date
from decimal import Decimal
from uuid import UUID, uuid4


class Transfer:
    def __init__(
        self,
        player_id: UUID,
        transfer_date: date,
        fee: Decimal,
        from_team_id: UUID | None = None,
        to_team_id: UUID | None = None,
        transfer_id: UUID | None = None,
    ):
        if not isinstance(player_id, UUID):
            raise TypeError("player_id must be a UUID")

        if transfer_id is not None and not isinstance(transfer_id, UUID):
            raise TypeError("transfer_id must be a UUID or None")

        if from_team_id is not None and not isinstance(from_team_id, UUID):
            raise TypeError("from_team_id must be a UUID or None")

        if to_team_id is not None and not isinstance(to_team_id, UUID):
            raise TypeError("to_team_id must be a UUID or None")

        if type(transfer_date) is not date:
            raise TypeError("transfer_date must be a date")

        if not isinstance(fee, Decimal):
            raise TypeError("fee must be a Decimal")

        if not fee.is_finite() or fee < 0:
            raise ValueError("Transfer fee must be finite and non-negative")

        if from_team_id == to_team_id:
            raise ValueError("Source and destination teams must differ")

        self._id = transfer_id if transfer_id is not None else uuid4()
        self._player_id = player_id
        self._from_team_id = from_team_id
        self._to_team_id = to_team_id
        self._transfer_date = transfer_date
        self._fee = fee

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def player_id(self) -> UUID:
        return self._player_id

    @property
    def from_team_id(self) -> UUID | None:
        return self._from_team_id

    @property
    def to_team_id(self) -> UUID | None:
        return self._to_team_id

    @property
    def transfer_date(self) -> date:
        return self._transfer_date

    @property
    def fee(self) -> Decimal:
        return self._fee

    def to_dict(self) -> dict[str, str | None]:
        return {
            "id": str(self.id),
            "player_id": str(self.player_id),
            "from_team_id": str(self.from_team_id) if self.from_team_id else None,
            "to_team_id": str(self.to_team_id) if self.to_team_id else None,
            "transfer_date": self.transfer_date.isoformat(),
            "fee": str(self.fee),
        }

    @classmethod
    def get_from_dict(cls, data: dict[str, str | None]) -> Transfer:
        def required(key: str) -> str:
            value = data[key]

            if not isinstance(value, str):
                raise TypeError(f"{key} must be a string")

            return value

        source = data["from_team_id"]
        destination = data["to_team_id"]

        return cls(
            transfer_id=UUID(required("id")),
            player_id=UUID(required("player_id")),
            from_team_id=UUID(source) if source is not None else None,
            to_team_id=UUID(destination) if destination is not None else None,
            transfer_date=date.fromisoformat(required("transfer_date")),
            fee=Decimal(required("fee")),
        )
