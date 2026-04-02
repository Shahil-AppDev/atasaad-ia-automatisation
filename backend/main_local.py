"""
Local test entrypoint — skips DB/Redis connection on startup.
Uses SQLite instead of PostgreSQL. Safe to run without Docker.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import configure_logging
from app.api.v1.router import api_router
from app.db.session import create_db_and_tables

# Import all models so SQLAlchemy registers them before create_all
import app.models.user      # noqa: F401
import app.models.video     # noqa: F401
import app.models.automation  # noqa: F401
import app.models.account   # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    await create_db_and_tables()
    yield


app = FastAPI(
    title="TikFlow AI API — Local Test",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/health")
async def health_check():
    return {"status": "ok", "version": "1.0.0", "mode": "local_test"}
