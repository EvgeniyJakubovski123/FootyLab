from datetime import date
from decimal import Decimal
from uuid import UUID

from footylab.models.transfers import Transfer
from footylab.repositories.transfer_repository import TransferRepository
from footylab.services.player_service import PlayerService
from footylab.services.team_service import TeamService
from footylab.storage.json_storage import JsonStorage


class TransferService:
    def __init__(
        self,
        player_service: PlayerService,
        team_service: TeamService,
        storage: JsonStorage[Transfer],
    ):
        self._player_service = player_service
        self._team_service = team_service
        self._storage = storage
        self._repository = TransferRepository()

        for transfer in storage.load():
            self._repository.add(transfer)

    def transfer_player(
        self,
        player_id: UUID,
        team_id: UUID,
        fee: Decimal = Decimal("0"),
    ) -> Transfer:
        if self._team_service.get_team_by_id(team_id) is None:
            raise ValueError("Team not found")

        return self._move(player_id, team_id, fee)

    def release_player(self, player_id: UUID) -> Transfer:
        return self._move(player_id, None, Decimal("0"))

    def _move(
        self,
        player_id: UUID,
        team_id: UUID | None,
        fee: Decimal,
    ) -> Transfer:
        player = self._player_service.get_player_by_id(player_id)

        if player is None:
            raise ValueError("Player not found")

        if player.team_id == team_id:
            if team_id is None:
                raise ValueError("Player is already a free agent")

            raise ValueError("Player already belongs to this team")

        transfer = Transfer(
            player_id=player.id,
            from_team_id=player.team_id,
            to_team_id=team_id,
            transfer_date=date.today(),
            fee=fee,
        )

        history = self._repository.get_all()

        player.change_team(team_id)

        try:
            self._player_service.save_players()
            self._storage.save(history + [transfer])

        except Exception:
            player.change_team(transfer.from_team_id)
            self._player_service.save_players()
            raise

        self._repository.add(transfer)

        return transfer

    def get_player_history(self, player_id: UUID) -> list[Transfer]:
        return self._repository.get_by_player(player_id)

    def get_team_history(self, team_id: UUID) -> list[Transfer]:
        return self._repository.get_by_team(team_id)
