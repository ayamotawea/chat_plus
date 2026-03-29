"""FastAPI application entrypoint for the CPV AI Agent service."""

from fastapi import FastAPI

from app import __version__
from app.api import api_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""

    application = FastAPI(title="CPV AI Agent", version=__version__)
    application.include_router(api_router)
    return application


app = create_app()
