"""Small, reusable helpers shared across the project.

Utilities in this module must stay free of project-specific business logic so
they can be reused safely by future discovery, evidence, and reporting modules.
"""

from __future__ import annotations

import hashlib
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml


def project_root() -> Path:
    """Return the repository root directory.

    The package lives in ``src/imp_hackathon``; walking three parents keeps the
    lookup independent of the current working directory.
    """
    return Path(__file__).resolve().parents[2]


def ensure_directory(path: str | Path) -> Path:
    """Create ``path`` (and its parents) if needed and return it as a ``Path``."""
    directory = Path(path).expanduser()
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def load_yaml_mapping(path: str | Path) -> dict[str, Any]:
    """Load a YAML file whose root must be a mapping.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
        ValueError: If the YAML is invalid or its root is not a mapping.
    """
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"YAML file not found: {file_path}")
    try:
        with file_path.open("r", encoding="utf-8") as handle:
            data = yaml.safe_load(handle)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid YAML in {file_path}: {exc}") from exc

    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError(f"YAML root must be a mapping: {file_path}")
    return data


def sha256_text(text: str) -> str:
    """Return the SHA-256 hex digest of UTF-8 encoded text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    """Return the SHA-256 hex digest of a file's contents."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def utc_now_iso() -> str:
    """Return the current UTC time as an ISO 8601 string with a ``Z`` suffix."""
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def mask_secret(value: str | None, visible_chars: int = 4) -> str:
    """Return a safe representation of a secret for logs and CLI output."""
    if not value:
        return "<not set>"
    if visible_chars < 0:
        raise ValueError("visible_chars must be non-negative")
    if visible_chars == 0 or len(value) <= visible_chars:
        return "***"
    return f"***{value[-visible_chars:]}"
