"""Shadow Garden configuration for Nocturne."""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Nocturne Conclave"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    DATABASE_URL: str = "sqlite:///./nocturne.db"
    SECRET_KEY: str = "shadow-garden-secret-key-change-in-production"
    ENCRYPTION_KEY: str = "byok-vault-encryption-key"
    WEBSOCKET_TIMEOUT: int = 300

    class Config:
        env_file = ".env"


settings = Settings()
