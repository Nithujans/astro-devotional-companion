from pydantic import Field, HttpUrl, SecretStr, field_validator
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
    cors_allowed_origins: tuple[str, ...] = ()

    @field_validator("cors_allowed_origins")
    @classmethod
    def validate_origins(cls, origins: tuple[str, ...]) -> tuple[str, ...]:
        for origin in origins:
            url = HttpUrl(origin)
            if (
                not url.host
                or "*" in origin
                or url.username
                or url.password
                or url.path != "/"
                or url.query is not None
                or url.fragment is not None
                or origin != str(url).removesuffix("/")
            ):
                raise ValueError(
                    "Expected a canonical HTTP(S) origin without credentials or path"
                )
        return origins
