from pydantic import BaseModel
from typing import List, Optional

class ProductSpec(BaseModel):
    label: str
    value: str

class Product(BaseModel):
    """
    Pydantic model representing the Product interface used in the frontend.
    """
    name: str
    category: str
    price: float
    description: str
    image: str
    notes: Optional[List[str]] = None
    specs: Optional[List[ProductSpec]] = None