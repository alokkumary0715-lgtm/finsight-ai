from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    APP_NAME: str = "FinSight AI"
    APP_ENV: str = "development"

    GEMINI_API_KEY: SecretStr
    GEMINI_MODEL: str = "gemini-3.5-flash-lite"

    TEMPERATURE: float = 0.1

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()