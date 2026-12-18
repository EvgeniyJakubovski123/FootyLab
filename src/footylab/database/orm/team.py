from uuid import UUID, uuid4

from sqlalchemy import String, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column

from footylab.database.base import Base


class TeamORM(Base):
    __tablename__ = "teams"

    __table_args__ = (
        CheckConstraint(
            "founded_year > 0",
            name="ck_teams_founded_year_positive",
        ),
    )
    external_id: Mapped[int | None] = mapped_column(unique=True)
    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        nullable=True,
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    founded_year: Mapped[int] = mapped_column(
        nullable=False,
    )

    stadium: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
