"""3090-agent config. Backends run on 192.168.86.173."""
from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AGENT_", extra="ignore")

    # Backend URLs (localhost when agent runs on same machine as services)
    vllm_url: str = Field(default="http://127.0.0.1:8000", alias="VLLM_URL")
    embed_url: str = Field(default="http://127.0.0.1:8001", alias="EMBED_URL")
    qdrant_url: str = Field(default="http://127.0.0.1:6333", alias="QDRANT_URL")

    port: int = Field(default=9000, alias="PORT")


settings = Settings()
