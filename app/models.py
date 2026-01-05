from pydantic import BaseModel
from typing import List, Optional

class Product(BaseModel):
    """
    Pydantic model representing the Product interface inferred from TypeScript usage.
    """
    name: str
    category: str
    price: float
    image: str
    description: str
    notes: Optional[List[str]] = None
