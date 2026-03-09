from pydantic import BaseModel


class MoveCommand(BaseModel):

    x: float
    y: float
    z: float


class JogCommand(BaseModel):

    axis: str
    direction: str