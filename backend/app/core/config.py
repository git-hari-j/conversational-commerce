from typing import Optional, Literal
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # LLM Configuration
    LLM_PROVIDER: str = Field(..., description="Provider name, e.g. azure_openai")
    LLM_MODEL: str = Field(..., description="Model name, e.g. gpt-5")
    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_API_KEY: str
    AZURE_OPENAI_API_VERSION: str = "2024-12-01-preview"
    LLM_TIMEOUT: int = 60

    # State Store
    LANGGRAPH_STATE_STORE: Literal["redis", "memory"] = "redis"
    REDIS_URL: str = "redis://localhost:6379/0"
    SESSION_TTL_SECONDS: int = 3600

    # Adobe Commerce
    ADOBE_BASE_URL: str
    ADOBE_ACCESS_TOKEN: str
    ADOBE_STORE_CODE: str = "default"

    # Observability
    ENABLE_TRACING: bool = True
    TRACE_BACKEND: str = "otel"
    TRACE_ENDPOINT: str = "http://localhost:4317"
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    # Business Logic / Guardrails
    MAX_API_RETRIES: int = 3
    ALLOW_ORDER_CANCEL: bool = True
    ALLOW_REFUNDS: bool = True
    REQUIRE_STOCK_CHECK: bool = True
    REQUIRE_ADDRESS_VALIDATION: bool = True

    PAYMENT_CAPTURE_MODE: Literal["manual", "auto"] = "manual"
    REFUND_MAX_PERCENT: int = 100

    ENABLE_FULFILLMENT_AGENT: bool = True
    ENABLE_PAYMENT_AGENT: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # Ignore extra fields in .env
        case_sensitive=True
    )

settings = Settings()
