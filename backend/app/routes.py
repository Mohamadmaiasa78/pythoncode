from fastapi import APIRouter, Query
from typing import List
from .models import Product

router = APIRouter()

# Categories defined in the frontend component
CATEGORIES = ['All', 'Beard', 'Hair', 'Face', 'Fragrance', 'Shave', 'Home', 'Lifestyle']

@router.get("/categories")
def get_categories() -> List[str]:
    return CATEGORIES

@router.get("/products", response_model=List[Product])
def get_products(category: str = Query("All", enum=CATEGORIES)):
    """
    Retrieve products, optionally filtered by category to match frontend logic.
    """
    # Logic to fetch products from DB would go here.
    # For filtered products, we would filter by category if it's not 'All'.
    return []