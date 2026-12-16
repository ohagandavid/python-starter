from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "My Python Application"
    environment: str = "development"
    database_url: str = "sqlite+aiosqlite:///./python_starter.db"


@lru_cache
def get_settings() -> Settings:
    return Settings()
