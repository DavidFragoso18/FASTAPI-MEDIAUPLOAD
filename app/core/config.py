
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List

class Settings(BaseSettings):
    APP_NAME: str = "Media Upload API"
    DEBUG: bool = False
    JWT_SECRET: str = Field("changeme", description="HS256 secret for JWT")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60
    DATABASE_URL: str = "sqlite:///./app.db"
    CORS_ORIGINS: List[str] = ["*"]
    AWS_REGION: str = "eu-west-1"
    S3_BUCKET: str = "your-bucket-name"
    S3_PREFIX: str = "uploads/"
    S3_PRESIGN_EXP: int = 900
    S3_MAX_BYTES: int = 20 * 1024 * 1024

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

settings = Settings()
