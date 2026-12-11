"""Module defining logic surrounding a player in a pick-up game of GridIron."""
from pydantic import BaseModel

from gridiron_pug_bot.position import Position
from gridiron_pug_bot.user import User


class PugPlayer(BaseModel):
    """Represents a Player in a pick-up game of GridIron."""
    user: User
    position: Position
