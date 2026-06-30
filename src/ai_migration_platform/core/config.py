from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_", env_file=".env", extra="ignore")

    name: str = "AI Workflow Migration Platform"
    env: Literal["local", "docker", "test", "prod"] = "local"
    debug: bool = False
    api_auth_enabled: bool = True
    api_key: str = Field(default="change-me", min_length=6)
    database_url: str = "sqlite+aiosqlite:///./local.db"
    log_level: str = "INFO"
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:8000"]


@lru_cache
def get_settings() -> Settings:
    return Settings()
