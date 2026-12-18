from urllib import response

import httpx
from footylab.schemas.team_schema import TeamSchema, TeamsResponseSchema

from FootyLab.src.footylab.models.team import Team


class FootballDataClient:
    BASE_URL = "https://api.football-data.org/v4/"

    def __init__(self, api_key: str):
        self._api_key = api_key

    def _get(self, endpoint: str) -> dict:
        response = httpx.get(
            f"{self.BASE_URL}{endpoint}",
            headers={"X-Auth-Token": self._api_key},
            timeout=15,
        )
        return response.json()

    def get_competition_teams(self, competition_code: str) -> list:
        data = self._get(f"competitions/{competition_code}/teams")
        response = TeamsResponseSchema.model_validate(data)
        return response.teams

    def get_team(self, team_id: int) -> TeamSchema:
        data = self._get(f"teams/{team_id}")
        return TeamSchema.model_validate(data)
