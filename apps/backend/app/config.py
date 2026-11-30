from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(hide_input_in_errors=True)

    postgres_host: str = "postgres"
    postgres_port: int = Field(default=5432, ge=1, le=65535)
    postgres_db: str
    postgres_user: str
    postgres_password: SecretStr
    redis_host: str = "redis"
    redis_port: int = Field(default=6379, ge=1, le=65535)
    health_timeout_seconds: float = Field(default=2, gt=0, le=5)
