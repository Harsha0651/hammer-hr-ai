from functools import lru_cache

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application
    APP_NAME: str = "Hammer AI"
    APP_VERSION: str = "1.0.0"
    APP_ENV: str = "development"
    APP_DEBUG: bool = False

    API_V1_PREFIX: str = "/api/v1"

    CORS_ORIGINS: list[str] = Field(
        default_factory=lambda: ["http://localhost:5173"]
    )

    LOG_LEVEL: str = "INFO"

    # Microsoft Foundry
    FOUNDRY_PROJECT_ENDPOINT: str
    FOUNDRY_MODEL: str

    # Azure AI Search
    AZURE_SEARCH_ENDPOINT: str
    AZURE_SEARCH_QUERY_KEY: SecretStr | None = None
    AZURE_SEARCH_INDEX: str
    AZURE_SEARCH_SEMANTIC_CONFIG: str

    # Retrieval
    RETRIEVAL_TOP_K: int = Field(default=5, ge=1, le=50)
    RETRIEVAL_VECTOR_K: int = Field(default=50, ge=1)

    # Azure Storage
    AZURE_STORAGE_ACCOUNT: str
    AZURE_STORAGE_CONTAINER: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()