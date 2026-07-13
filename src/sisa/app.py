from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core import model

app = FastAPI(title="SISA - SITR Intelligent Storage Analyzer", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

from .api import router as api_router  # noqa: E402
app.include_router(api_router, prefix="/api/v1")
