from pydantic import BaseModel
from typing import Optional

class Product(BaseModel):
    """
    Represents the Product data structure used in the frontend.
    Matched fields from ProductGrid.tsx usage: id, name, category, image, price.
    """
    id: int
    name: str
    category: str
    image: str
    price: float
    description: Optional[str] = None