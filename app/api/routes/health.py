"""Health check endpoints."""

from fastapi import APIRouter
from pydantic import BaseModel

from app import __version__


class HealthResponse(BaseModel):
    """Response model for the service health endpoint."""

    status: str
    version: str


router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
async def get_health() -> HealthResponse:
    """Return the service health status and current version."""

    return HealthResponse(status="ok", version=__version__)
