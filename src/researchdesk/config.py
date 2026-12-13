"""Environment-backed application settings."""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping

_LOG_LEVELS = {"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"}


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings loaded from environment variables."""

    environment: str = "development"
    log_level: str = "INFO"
    data_dir: Path = Path("data")
    llm_api_key: str | None = None

    @classmethod
    def from_env(cls, environ: Mapping[str, str] | None = None) -> "Settings":
        """Create settings from the process environment or a supplied mapping."""
        source = os.environ if environ is None else environ
        environment = source.get("RESEARCHDESK_ENV", "development").strip()
        log_level = source.get("RESEARCHDESK_LOG_LEVEL", "INFO").strip().upper()
        data_dir = source.get("RESEARCHDESK_DATA_DIR", "data").strip()
        api_key = source.get("RESEARCHDESK_LLM_API_KEY", "").strip()

        if not environment:
            raise ValueError("RESEARCHDESK_ENV must not be empty")
        if log_level not in _LOG_LEVELS:
            valid_levels = ", ".join(sorted(_LOG_LEVELS))
            raise ValueError(f"RESEARCHDESK_LOG_LEVEL must be one of: {valid_levels}")
        if not data_dir:
            raise ValueError("RESEARCHDESK_DATA_DIR must not be empty")

        return cls(
            environment=environment,
            log_level=log_level,
            data_dir=Path(data_dir),
            llm_api_key=api_key or None,
        )
