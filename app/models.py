from pydantic import BaseModel
from typing import List


class Item(BaseModel):
    name: str
    value: float


class Payload(BaseModel):
    items: List[Item]
