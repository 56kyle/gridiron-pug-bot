"""Module defining a team in a match of GridIron."""
from pydantic import BaseModel

from gridiron_pug_bot.pug_player import PugPlayer
from gridiron_pug_bot.user import User


class PugTeam(BaseModel):
    """Represents a Team in a pick-up match of GridIron."""
    drafter: User
    players: list[PugPlayer]
