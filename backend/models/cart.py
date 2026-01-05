from pydantic import BaseModel
from typing import Optional

class CartItem(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    image: str

class CartUpdate(BaseModel):
    delta: int