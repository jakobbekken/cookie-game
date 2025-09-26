from pydantic import BaseModel


class Action(BaseModel):
    production: int
    cost: int


class RoundResult(BaseModel):
    player_id: str
    sales: int
    earnings: int
