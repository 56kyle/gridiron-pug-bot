"""Module defining what a User is and the logic surrounding them."""
from pydantic import BaseModel


class User(BaseModel):
    """Represents a given User looking to play a GridIron Pug."""
    discord_name: str
    discord_id: int
    steam_name: str | None = None
    steam_id: int | None = None
