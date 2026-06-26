from fastapi import FastAPI

from app.database.base import Base
from app.database.session import engine
from app.api.routers.auth import router as auth_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Atlas AI",
    description="AI Workflow Automation Platform",
    version="0.1.0",
)

app.include_router(auth_router)

@app.get("/")
async def root():
    return {
        "app": "Atlas AI",
        "status": "running",
        "message": "Welcome to Atlas AI 🚀",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


@app.get("/health/db")
async def database_health():
    return {
        "database": "connected"
    }