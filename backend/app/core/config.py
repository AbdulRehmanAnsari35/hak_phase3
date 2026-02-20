from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    NEON_DB_URL: str
    
    # Use local SQLite for development
    USE_LOCAL_DB: bool = False
    
    # Authentication settings
    BETTER_AUTH_SECRET: str
    BETTER_AUTH_URL: str

    # Frontend URL for CORS
    FRONTEND_URL: str = "http://localhost:3000"

    # JWT settings
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()