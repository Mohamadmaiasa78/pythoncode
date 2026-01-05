from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI(title="Civaro Backend")

# NOTE: In a production environment, the frontend (React) should be built 
# using a tool like Vite or Webpack, and the resulting 'dist' folder 
# should be served as static files or via a reverse proxy (Nginx).

# Placeholder for serving static assets if frontend build exists
if os.path.exists("../frontend/dist"):
    app.mount("/", StaticFiles(directory="../frontend/dist", html=True), name="static")

@app.get("/api/health")
def health_check():
    """Basic API health check endpoint."""
    return {"status": "online", "service": "Civaro API"}
