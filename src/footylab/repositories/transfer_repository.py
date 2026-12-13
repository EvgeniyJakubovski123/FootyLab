from uuid import UUID

from footylab.models.transfers import Transfer


class TransferRepository:
    def __init__(self):
        self._transfers: list[Transfer] = []

    def add(self, transfer: Transfer) -> None:
        if any(existing.id == transfer.id for existing in self._transfers):
            raise ValueError("Transfer with the same ID already exists")

        self._transfers.append(transfer)

    def get_all(self) -> list[Transfer]:
        return self._transfers.copy()

    def get_by_id(self, transfer_id: UUID) -> Transfer | None:
        for transfer in self._transfers:
            if transfer.id == transfer_id:
                return transfer

        return None

    def get_by_player(self, player_id: UUID) -> list[Transfer]:
        return [
            transfer for transfer in self._transfers if transfer.player_id == player_id
        ]

    def get_by_team(self, team_id: UUID) -> list[Transfer]:
        return [
            transfer
            for transfer in self._transfers
            if transfer.from_team_id == team_id or transfer.to_team_id == team_id
        ]

    def get_incoming_transfers(self, team_id: UUID) -> list[Transfer]:
        return [
            transfer for transfer in self._transfers if transfer.to_team_id == team_id
        ]

    def get_outgoing_transfers(self, team_id: UUID) -> list[Transfer]:
        return [
            transfer for transfer in self._transfers if transfer.from_team_id == team_id
        ]
