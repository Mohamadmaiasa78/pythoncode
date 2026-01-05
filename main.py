from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from models import Product

app = FastAPI()

# Serve frontend static assets
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_root():
    return {"message": "Civaro API is running. Frontend assets available at /static."}

@app.get("/api/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    # Placeholder for database logic
    return {
        "name": "Sample Product",
        "category": "Scent",
        "price": 120.00,
        "description": "A sample description.",
        "image": "/path/to/image.jpg",
        "notes": ["Wood", "Amber"],
        "specs": [{"label": "Volume", "value": "50ml"}]
    }