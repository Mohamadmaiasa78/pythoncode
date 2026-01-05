from fastapi import APIRouter
from typing import List
from backend.models import CategoryItem

router = APIRouter()

# Extracted data from the frontend component
CATEGORIES = [
    CategoryItem(name='Face', image='/face.png'),
    CategoryItem(name='Cleansing', image='/cleansing.png'),
    CategoryItem(name='Body', image='/body.png'),
    CategoryItem(name='Multi-use', image='/multi-use.png'),
    CategoryItem(name='Deodorant', image='/deoderant.png'),
    CategoryItem(name='Specimen', image='/specimen.png'),
]

@router.get("/categories", response_model=List[CategoryItem])
async def get_categories():
    """
    Retrieve the list of categories.
    This replaces the hardcoded constant in the frontend with a dynamic API endpoint.
    """
    return CATEGORIES
