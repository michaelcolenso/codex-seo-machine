"""Configuration primitives for SEO Arbitrage Platform v3.

The module intentionally works without third-party dependencies so Phase 0 can be
validated on a fresh machine. If pydantic-settings is installed later, these
field names map directly to environment variables in `.env.example`.
"""
from __future__ import annotations

from dataclasses import dataclass, fields
import os
from pathlib import Path


def _env(name: str, default: str) -> str:
    value = os.getenv(name)
    return default if value is None or value == "" else value


@dataclass(frozen=True)
class Settings:
    environment: str = "local"
    log_level: str = "INFO"
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    llm_provider: str = "openai"
    llm_model: str = "gpt-4o-mini"
    chroma_host: str = "localhost"
    chroma_port: int = 8000
    redis_url: str = "redis://localhost:6379/0"
    duckdb_path: str = "data/seo_arbitrage.duckdb"
    sqlite_path: str = "data/seo_arbitrage.sqlite3"
    plausible_base_url: str = "http://localhost:8001"
    plausible_api_key: str = ""
    plausible_site_id: str = "local.test"
    deploy_provider: str = "local"
    fly_api_token: str = ""
    vercel_token: str = ""
    aws_access_key_id: str = ""
    aws_secret_access_key: str = ""
    s3_bucket: str = ""
    s3_region: str = "us-east-1"
    default_staging_domain: str = "localhost"
    default_production_domain: str = "example.com"

    @property
    def chroma_url(self) -> str:
        return f"http://{self.chroma_host}:{self.chroma_port}"

    def ensure_local_paths(self) -> None:
        for attr in ("duckdb_path", "sqlite_path"):
            Path(getattr(self, attr)).parent.mkdir(parents=True, exist_ok=True)


def load_settings() -> Settings:
    kwargs = {}
    for field in fields(Settings):
        env_name = field.name.upper()
        raw = _env(env_name, str(field.default))
        kwargs[field.name] = int(raw) if field.type is int or field.name == "chroma_port" else raw
    settings = Settings(**kwargs)
    settings.ensure_local_paths()
    return settings
