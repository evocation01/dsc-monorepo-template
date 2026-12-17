"""Pydantic-like typed configuration loaders from environment variables.

Loads all system configuration via :class:`pydantic_settings.BaseSettings`
from environment variables prefixed with ``AEGIS_``. Nothing is hardcoded
here that should be secret; every sensitive value must come from the
environment (``.env`` files are excluded via :file:`.gitignore`).
"""

from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["AppSettings"]


class AppSettings(BaseSettings):
    """Typed application settings loaded from environment variables.

    Environment variables use the ``DSC_`` prefix, e.g.
    ``DSC_APP_NAME=dsc-monorepo-template``.
    """

    model_config = SettingsConfigDict(
        env_prefix="DSC_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = Field(
        default="dsc-monorepo-template",
        description="Application name used for logging and metrics.",
    )
    log_level: str = Field(
        default="INFO",
        description="Python logging level.",
    )
    duckdb_memory_limit: str = Field(
        default="6GB",
        description="DuckDB memory limit for bounded-memory operations.",
    )
    default_device: str = Field(
        default="auto",
        description="Preferred PyTorch device (cuda/mps/cpu/auto).",
    )
    seed: int = Field(
        default=42,
        description="Default random seed for reproducibility.",
    )
    device_memory_guard_min_gb: int = Field(
        default=2,
        description="Minimum allowed memory limit in GB.",
    )
    device_memory_guard_max_gb: int = Field(
        default=8,
        description="Maximum allowed memory limit in GB.",
    )
    duckdb_read_only: bool = Field(
        default=False,
        description="Open DuckDB connections in read-only mode by default.",
    )
