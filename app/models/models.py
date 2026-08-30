from pydantic import BaseModel
from typing import Literal


class Interaction(BaseModel):
    session_id: str
    user_id: str
    product_id: str
    event: str
    duration: float = 0
    score: int = 0