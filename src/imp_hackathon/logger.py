"""Centralized logging configuration for IMPHNEN-HACKATHON-303.

The project uses the standard library ``logging`` module. Console output goes
to stderr so command results written to stdout remain easy to parse.
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

from .utils import ensure_directory

LOGGER_NAMESPACE = "imp_hackathon"
DEFAULT_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
DEFAULT_LOG_LEVEL = "INFO"


def _resolve_level(level: str | int) -> int:
    """Convert a level name or numeric value into a logging level."""
    if isinstance(level, int):
        return level
    resolved = logging.getLevelName(level.strip().upper())
    if not isinstance(resolved, int):
        raise ValueError(f"Unsupported log level: {level!r}")
    return resolved


def configure_logging(
    level: str | int = DEFAULT_LOG_LEVEL,
    log_file: str | Path | None = None,
    log_format: str = DEFAULT_LOG_FORMAT,
) -> logging.Logger:
    """Configure and return the project's root logger.

    The function is idempotent: existing handlers on the project logger are
    removed first, so repeated calls (for example in tests) do not duplicate
    output. An optional file handler writes UTF-8 logs to ``log_file``.
    """
    logger = logging.getLogger(LOGGER_NAMESPACE)
    logger.setLevel(_resolve_level(level))
    logger.propagate = False

    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()

    formatter = logging.Formatter(log_format)

    console_handler = logging.StreamHandler(stream=sys.stderr)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    if log_file:
        target = Path(log_file).expanduser()
        ensure_directory(target.parent)
        file_handler = logging.FileHandler(target, encoding="utf-8")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger


def get_logger(name: str | None = None) -> logging.Logger:
    """Return a logger namespaced under ``imp_hackathon``."""
    if not name:
        return logging.getLogger(LOGGER_NAMESPACE)
    return logging.getLogger(f"{LOGGER_NAMESPACE}.{name}")
