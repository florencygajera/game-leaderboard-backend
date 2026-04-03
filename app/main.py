from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import loguru
from .config import settings
from .database import engine
from .routers import api
from sqlmodel import SQLModel

# Logging
loguru.logger.add("app.log", rotation="10 MB", level="INFO")

app = FastAPI(title="Game Leaderboard API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda req, exc: JSONResponse(
    status_code=429, content={"detail": "Rate limit exceeded"}
))

# Include routers
app.include_router(api.router)

@app.on_event("startup")
async def startup():
    # Create tables
    from . import models
    async with engine.begin() as conn:
        await conn.run_sync(models.SQLModel.metadata.create_all)

@app.get("/")
async def root():
    return {"message": "Game Leaderboard API is running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

