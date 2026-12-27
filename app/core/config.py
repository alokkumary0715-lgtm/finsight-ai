from typing import Literal
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "FinSight AI"
    APP_ENV: str = "development"

    GEMINI_API_KEY: SecretStr
    GEMINI_MODEL: str = "gemini-3.5-flash-lite"

    TEMPERATURE: float = 0.1

    MCP_TRANSPORT: Literal["stdio", "streamable_http"] = "stdio"
    MCP_SERVER_URL: str = "http://127.0.0.1:8001/mcp"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()