"""Module defining what a GridIron pick up game is and the logic surrounding one."""
from pydantic import BaseModel

from gridiron_pug_bot.pug_team import PugTeam


class Pug(BaseModel):
    """Represents a GridIron pick up game aka Pug."""
    teams: list[PugTeam]

