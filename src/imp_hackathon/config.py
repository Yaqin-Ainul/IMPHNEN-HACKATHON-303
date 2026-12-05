"""Configuration loading for IMPHNEN-HACKATHON-303.

Configuration is layered in a predictable order:

1. Safe built-in defaults.
2. ``config/settings.yaml`` for non-secret settings.
3. Environment variables (optionally loaded from ``.env``) for secrets and
   local overrides.

Secrets are never stored in YAML and are excluded from ``repr`` output.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:  # pragma: no cover - only exercised when python-dotenv is unavailable
    from dotenv import dotenv_values
except ImportError:  # pragma: no cover
    dotenv_values = None  # type: ignore[assignment]

from .logger import DEFAULT_LOG_FORMAT
from .utils import load_yaml_mapping, project_root

DEFAULT_PROJECT_NAME = "IMPHNEN-HACKATHON-303"
DEFAULT_DATABASE_URL = "sqlite:///database/cases.db"
VALID_LOG_LEVELS = frozenset({"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG", "NOTSET"})


class ConfigurationError(ValueError):
    """Raised when configuration cannot be loaded or is structurally invalid."""


@dataclass(frozen=True, slots=True)
class ProjectSettings:
    """Human-facing project metadata."""

    name: str = DEFAULT_PROJECT_NAME
    environment: str = "development"


@dataclass(frozen=True, slots=True)
class PathSettings:
    """Resolved project directories."""

    root: Path
    config: Path
    data: Path
    workspace: Path
    database: Path


@dataclass(frozen=True, slots=True)
class LoggingSettings:
    """Logging level, format, and optional file destination."""

    level: str = "INFO"
    format: str = DEFAULT_LOG_FORMAT
    file: Path | None = None


@dataclass(frozen=True, slots=True)
class NetraSettings:
    """Configuration for the officially required Netra API.

    The API key is hidden from ``repr`` to reduce accidental exposure in logs.
    No default endpoint or model name is assumed; both must be verified against
    the organizer documentation.
    """

    api_key: str = field(default="", repr=False)
    base_url: str = ""
    model: str = ""
    timeout_seconds: float = 60.0
    max_retries: int = 2

    @property
    def configured(self) -> bool:
        """Return ``True`` when the values required for an API call are set."""
        return bool(self.api_key and self.base_url and self.model)


@dataclass(frozen=True, slots=True)
class DatabaseSettings:
    """Local database connection string."""

    url: str = DEFAULT_DATABASE_URL


@dataclass(frozen=True, slots=True)
class ResearchSettings:
    """Responsible-collection guardrails shared by future modules."""

    request_timeout_seconds: float = 20.0
    request_delay_seconds: float = 2.0
    max_concurrency: int = 2
    user_agent: str = "IMPHNEN-HACKATHON-303-research/0.1"


@dataclass(frozen=True, slots=True)
class Settings:
    """Complete, immutable application configuration."""

    project: ProjectSettings
    paths: PathSettings
    logging: LoggingSettings
    netra: NetraSettings
    database: DatabaseSettings
    research: ResearchSettings
    warnings: tuple[str, ...] = ()


def _mapping(value: Any, *, label: str) -> dict[str, Any]:
    """Validate that a YAML value is a mapping (or absent)."""
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise ConfigurationError(f"'{label}' must be a YAML mapping")
    return value


def _resolve_path(root: Path, value: Any, fallback: str) -> Path:
    """Resolve a possibly relative path against the repository root."""
    raw = fallback if value in (None, "") else value
    path = Path(str(raw)).expanduser()
    if not path.is_absolute():
        path = root / path
    return path.resolve()


def _as_float(value: Any, *, label: str, default: float) -> float:
    if value is None or value == "":
        return default
    try:
        return float(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError(f"'{label}' must be a number, got {value!r}") from exc


def _as_int(value: Any, *, label: str, default: int) -> int:
    if value is None or value == "":
        return default
    try:
        return int(value)
    except (TypeError, ValueError) as exc:
        raise ConfigurationError(f"'{label}' must be an integer, got {value!r}") from exc


def _absolute_if_relative(root: Path, path: Path) -> Path:
    return path if path.is_absolute() else (root / path).resolve()


def load_settings(
    config_dir: str | Path | None = None,
    env_file: str | Path | None = None,
    environ: Mapping[str, str] | None = None,
) -> Settings:
    """Load layered configuration without mutating ``os.environ``.

    Args:
        config_dir: Directory containing ``settings.yaml``. Defaults to
            ``<project-root>/config``.
        env_file: Optional ``.env`` file. Defaults to ``<project-root>/.env``.
        environ: Optional environment mapping for testing or embedding. Defaults
            to ``os.environ``. Values from ``.env`` never override this mapping.

    Raises:
        ConfigurationError: If YAML structure, levels, or numeric values are
            invalid.
    """
    root = project_root()

    config_path = _absolute_if_relative(root, Path(config_dir).expanduser()) if config_dir else (
        root / "config"
    ).resolve()

    env_path = _absolute_if_relative(root, Path(env_file).expanduser()) if env_file else (
        root / ".env"
    )
    env = dict(environ if environ is not None else os.environ)
    warnings: list[str] = []

    if dotenv_values is not None:
        if env_path.is_file():
            for key, value in dotenv_values(env_path).items():
                if value is not None and key not in env:
                    env[key] = value
    elif env_path.is_file():
        warnings.append("python-dotenv is not installed; .env values were not loaded.")

    settings_path = config_path / "settings.yaml"
    if settings_path.is_file():
        raw = load_yaml_mapping(settings_path)
    else:
        raw = {}
        warnings.append(f"Settings file not found; using defaults: {settings_path}")

    project_raw = _mapping(raw.get("project"), label="project")
    paths_raw = _mapping(raw.get("paths"), label="paths")
    logging_raw = _mapping(raw.get("logging"), label="logging")
    netra_raw = _mapping(raw.get("netra"), label="netra")
    database_raw = _mapping(raw.get("database"), label="database")
    research_raw = _mapping(raw.get("research"), label="research")

    project = ProjectSettings(
        name=str(project_raw.get("name") or DEFAULT_PROJECT_NAME).strip(),
        environment=str(project_raw.get("environment") or "development").strip(),
    )

    paths = PathSettings(
        root=root,
        config=config_path,
        data=_resolve_path(root, paths_raw.get("data_dir"), "data"),
        workspace=_resolve_path(root, paths_raw.get("workspace_dir"), "workspace"),
        database=_resolve_path(root, paths_raw.get("database_dir"), "database"),
    )

    log_level = str(env.get("LOG_LEVEL") or logging_raw.get("level") or "INFO").strip().upper()
    if log_level not in VALID_LOG_LEVELS:
        raise ConfigurationError(
            f"Invalid LOG_LEVEL {log_level!r}; expected one of {sorted(VALID_LOG_LEVELS)}"
        )
    log_file_raw = logging_raw.get("file")
    logging_settings = LoggingSettings(
        level=log_level,
        format=str(logging_raw.get("format") or DEFAULT_LOG_FORMAT),
        file=_resolve_path(root, log_file_raw, "logs/app.log") if log_file_raw else None,
    )

    netra = NetraSettings(
        api_key=str(env.get("NETRA_API_KEY") or "").strip(),
        base_url=str(env.get("NETRA_BASE_URL") or netra_raw.get("base_url") or "").strip(),
        model=str(env.get("NETRA_MODEL") or netra_raw.get("model") or "").strip(),
        timeout_seconds=_as_float(
            netra_raw.get("timeout_seconds"), label="netra.timeout_seconds", default=60.0
        ),
        max_retries=_as_int(netra_raw.get("max_retries"), label="netra.max_retries", default=2),
    )

    database_url = str(
        env.get("DATABASE_URL") or database_raw.get("url") or DEFAULT_DATABASE_URL
    ).strip()
    if not database_url:
        raise ConfigurationError("DATABASE_URL must not be empty")

    research = ResearchSettings(
        request_timeout_seconds=_as_float(
            research_raw.get("request_timeout_seconds"),
            label="research.request_timeout_seconds",
            default=20.0,
        ),
        request_delay_seconds=_as_float(
            research_raw.get("request_delay_seconds"),
            label="research.request_delay_seconds",
            default=2.0,
        ),
        max_concurrency=_as_int(
            research_raw.get("max_concurrency"),
            label="research.max_concurrency",
            default=2,
        ),
        user_agent=str(
            research_raw.get("user_agent") or "IMPHNEN-HACKATHON-303-research/0.1"
        ).strip(),
    )

    return Settings(
        project=project,
        paths=paths,
        logging=logging_settings,
        netra=netra,
        database=DatabaseSettings(url=database_url),
        research=research,
        warnings=tuple(warnings),
    )


def validate_settings(settings: Settings) -> list[str]:
    """Validate a loaded configuration and return non-fatal warnings.

    Missing Netra credentials are warnings, not errors: the foundation must run
    before the AI-analysis module is implemented.

    Raises:
        ConfigurationError: If a value is structurally unsafe or invalid.
    """
    warnings = list(settings.warnings)

    if settings.netra.base_url and not settings.netra.base_url.startswith(("http://", "https://")):
        raise ConfigurationError("NETRA_BASE_URL must start with http:// or https://")
    if settings.netra.base_url.startswith("http://"):
        warnings.append("NETRA_BASE_URL does not use HTTPS; verify this with the organizer.")
    if settings.netra.timeout_seconds <= 0:
        raise ConfigurationError("netra.timeout_seconds must be positive")
    if settings.netra.max_retries < 0:
        raise ConfigurationError("netra.max_retries must be zero or greater")
    if settings.research.request_timeout_seconds <= 0:
        raise ConfigurationError("research.request_timeout_seconds must be positive")
    if settings.research.request_delay_seconds < 0:
        raise ConfigurationError("research.request_delay_seconds must not be negative")
    if settings.research.max_concurrency < 1:
        raise ConfigurationError("research.max_concurrency must be at least 1")

    if not settings.netra.api_key:
        warnings.append("NETRA_API_KEY is not set; AI-assisted analysis is unavailable.")
    if not settings.netra.base_url:
        warnings.append(
            "NETRA_BASE_URL is not set; verify the official endpoint in the organizer handbook."
        )
    if not settings.netra.model:
        warnings.append(
            "NETRA_MODEL is not set; verify the official model name in the organizer handbook."
        )

    return warnings
