from functools import lru_cache
from typing import Any

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or `.env`."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    gcp_project_id: str | None = None
    firestore_database_id: str = "(default)"
    firestore_emulator_host: str | None = None
    google_application_credentials: str | None = None

    @field_validator(
        "gcp_project_id",
        "firestore_emulator_host",
        "google_application_credentials",
        mode="before",
    )
    @classmethod
    def blank_str_to_none(cls, value: Any) -> Any:
        if isinstance(value, str):
            stripped = value.strip()
            return stripped or None
        return value


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
