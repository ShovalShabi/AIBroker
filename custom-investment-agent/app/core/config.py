from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    DATABASE_URL: str = Field(default="postgresql+psycopg://postgres:postgres@db:5432/investment_agent")
    QDRANT_URL: str = Field(default="http://qdrant:6333")
    OPENAI_API_KEY: str = Field(default="")
    ALPACA_API_KEY: str = Field(default="")
    ALPACA_SECRET_KEY: str = Field(default="")
    ALPACA_PAPER_BASE_URL: str = Field(default="https://paper-api.alpaca.markets")
    ENABLE_LIVE_TRADING: bool = Field(default=False)

    def validate_safety(self) -> None:
        if self.ENABLE_LIVE_TRADING:
            raise ValueError("Live trading is disabled. Set ENABLE_LIVE_TRADING=false.")


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.validate_safety()
    return settings
