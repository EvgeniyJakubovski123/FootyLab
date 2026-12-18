from pydantic import BaseModel, Field


class AreaSchema(BaseModel):
    name: str = Field(min_length=1)


class TeamSchema(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=1)
    founded: int | None = Field(default=None, gt=0)
    venue: str | None = None
    address: str | None = None
    crest: str | None = None
    website: str | None = None
    area: AreaSchema


class TeamsResponseSchema(BaseModel):
    teams: list[TeamSchema]
