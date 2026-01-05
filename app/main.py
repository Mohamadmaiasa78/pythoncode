from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Serve the frontend static files (where the React components reside)
app.mount("/static", StaticFiles(directory="../static"), name="static")

@app.get("/")
async def root():
    return {"message": "Civaro Backend is running"}
