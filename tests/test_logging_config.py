"""Tests for structured logging."""

import json
import logging

from researchdesk.config import Settings
from researchdesk.logging_config import JsonFormatter, configure_logging


def test_logging_emits_structured_json() -> None:
    log_record = logging.LogRecord(
        "researchdesk.test", logging.INFO, __file__, 1, "Sample event", (), None
    )
    log_record.event = "document_loaded"
    log_record.request_id = "r-1"

    record = json.loads(JsonFormatter().format(log_record))
    assert record["level"] == "INFO"
    assert record["logger"] == "researchdesk.test"
    assert record["message"] == "Sample event"
    assert record["event"] == "document_loaded"
    assert record["request_id"] == "r-1"
    assert record["timestamp"].endswith("Z")


def test_configure_logging_accepts_settings() -> None:
    root_logger = logging.getLogger()
    original_handlers = root_logger.handlers[:]
    original_level = root_logger.level

    try:
        configure_logging(Settings(log_level="WARNING"))
        assert root_logger.level == logging.WARNING
    finally:
        root_logger.handlers = original_handlers
        root_logger.setLevel(original_level)
