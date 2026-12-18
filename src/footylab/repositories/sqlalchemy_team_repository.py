from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.orm import Session

from footylab.database.orm.team import TeamORM
from footylab.models.team import Team


class SQLAlchemyTeamRepository:
    def __init__(self, session: Session):
        self._session = session

    @staticmethod
    def _to_domain(team: TeamORM) -> Team:
        return Team(
            team_id=team.id,
            external_id=team.external_id,
            name=team.name,
            country=team.country,
            city=team.city,
            founded_year=team.founded_year,
            stadium=team.stadium,
        )

    @staticmethod
    def _to_orm(team: Team) -> TeamORM:
        return TeamORM(
            id=team.id,
            external_id=team.external_id,
            name=team.name,
            country=team.country,
            city=team.city,
            founded_year=team.founded_year,
            stadium=team.stadium,
        )

    def add_team(self, team: Team) -> None:
        if self._session.get(TeamORM, team.id) is not None:
            raise ValueError("Team already exists")

        orm_team = self._to_orm(team)

        self._session.add(orm_team)
        self._session.flush()

    def get_team_by_id(self, team_id: UUID) -> Team | None:
        team = self._session.get(TeamORM, team_id)

        if team is None:
            return None

        return self._to_domain(team)

    def get_all_teams(self) -> list[Team]:
        statement = select(TeamORM).order_by(TeamORM.name)

        teams = self._session.scalars(statement).all()

        return [self._to_domain(team) for team in teams]

    def get_team_by_name(self, name: str) -> Team | None:
        statement = (
            select(TeamORM)
            .where(func.lower(TeamORM.name) == name.lower())
            .order_by(TeamORM.id)
            .limit(1)
        )

        team = self._session.scalars(statement).first()

        if team is None:
            return None

        return self._to_domain(team)

    def get_teams_by_country(self, country: str) -> list[Team]:
        statement = select(TeamORM).where(
            func.lower(TeamORM.country) == country.lower()
        )

        teams = self._session.scalars(statement).all()

        return [self._to_domain(team) for team in teams]

    def remove_team(self, team_id: UUID) -> bool:
        team = self._session.get(TeamORM, team_id)

        if team is None:
            return False

        self._session.delete(team)
        self._session.flush()

        return True

    def get_team_by_external_id(
        self,
        external_id: int,
    ) -> Team | None:
        statement = select(TeamORM).where(TeamORM.external_id == external_id)

        team = self._session.scalars(statement).one_or_none()

        if team is None:
            return None

        return self._to_domain(team)
