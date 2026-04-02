from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    APP_ENV: str = "development"
    APP_SECRET_KEY: str = "change_me_in_production"

    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@db:5432/tiktok_saas"
    REDIS_URL: str = "redis://redis:6379/0"

    JWT_SECRET: str = "change_me"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 1440

    OPENAI_API_KEY: str = ""

    TIKTOK_CLIENT_KEY: str = ""
    TIKTOK_CLIENT_SECRET: str = ""
    TIKTOK_REDIRECT_URI: str = "http://localhost:3000/api/auth/tiktok/callback"

    N8N_WEBHOOK_BASE_URL: str = "http://n8n:5678/webhook"
    N8N_WEBHOOK_SECRET: str = "change_me"

    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    ALLOWED_HOSTS: List[str] = ["*"]

    SENTRY_DSN: str = ""


settings = Settings()
