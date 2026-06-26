from fastapi import FastAPI

app = FastAPI(
    title="Atlas AI",
    description="AI Workflow Automation Platform",
    version="0.1.0",
)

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