from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.controllers import router as api_router

app = FastAPI()

# Mount the API router
app.include_router(api_router, prefix="/api")

# Serve frontend static files
# Ideally, in a real production build, React is built to a 'dist' folder which is served here.
# For this conversion context, we serve the source directory structure.
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)