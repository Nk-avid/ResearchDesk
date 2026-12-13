"""Tests for environment-backed settings."""

from pathlib import Path

import pytest

from researchdesk.config import Settings


def test_settings_load_environment_values() -> None:
    settings = Settings.from_env(
        {
            "RESEARCHDESK_ENV": "test",
            "RESEARCHDESK_LOG_LEVEL": "debug",
            "RESEARCHDESK_DATA_DIR": "tmp/data",
            "RESEARCHDESK_LLM_API_KEY": "example-key",
        }
    )

    assert settings.environment == "test"
    assert settings.log_level == "DEBUG"
    assert settings.data_dir == Path("tmp/data")
    assert settings.llm_api_key == "example-key"


def test_settings_use_defaults_when_values_are_missing() -> None:
    settings = Settings.from_env({})

    assert settings.environment == "development"
    assert settings.log_level == "INFO"
    assert settings.data_dir == Path("data")
    assert settings.llm_api_key is None


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("RESEARCHDESK_ENV", ""),
        ("RESEARCHDESK_LOG_LEVEL", "verbose"),
        ("RESEARCHDESK_DATA_DIR", " "),
    ],
)
def test_settings_reject_invalid_values(name: str, value: str) -> None:
    with pytest.raises(ValueError):
        Settings.from_env({name: value})
