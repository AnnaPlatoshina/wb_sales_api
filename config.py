from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl
from typing import Optional


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./wb_sales.db"
    REDIS_URL: Optional[str] = "redis://localhost:6379"
    WB_API_BASE_URL: str = "https://card.wb.ru/cards/v1/detail"

    class Config:
        env_file = ".env"


settings = Settings()