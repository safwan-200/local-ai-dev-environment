"""Environment-based configuration for the local AI stack."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Local AI Development Environment"
    app_version: str = "0.1.0"

    # Ollama configuration
    ollama_url: str = "http://ollama:11434"
    generation_model: str = "qwen2.5:1.5b"
    embedding_model: str = "all-minilm:latest"

    # Qdrant configuration
    qdrant_url: str = "http://qdrant:6333"
    qdrant_api_key: str | None = None
    collection_name: str = "local_ai_documents"
    embedding_dimension: int = Field(default=384, gt=0)

    # Inference configuration
    request_timeout: float = Field(default=120.0, gt=0)
    temperature: float = Field(default=0.0, ge=0, le=2)
    seed: int = 42
    max_tokens: int = Field(default=256, gt=0)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
