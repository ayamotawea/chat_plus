"""Centralized application settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables and `.env`."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    LLM_PROVIDER: Literal["openai", "anthropic"] = "openai"
    LLM_MODEL_STRONG: str = "gpt-5.4"
    LLM_MODEL_CHEAP: str = "gpt-5.4-mini"
    LLM_TIMEOUT: float = Field(default=30.0, gt=0)
    CHATPLUS_URL: str = "http://localhost:8001"
    CHATPLUS_API_KEY: SecretStr | None = None
    RDAPP_BASE_URL: str = "http://localhost:8002"
    RDAPP_JWT_SECRET: SecretStr | None = None
    SESSION_MEMORY_SIZE: int = Field(default=10, ge=1)
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"


@lru_cache
def get_settings() -> Settings:
    """Return a cached settings instance."""

    return Settings()
