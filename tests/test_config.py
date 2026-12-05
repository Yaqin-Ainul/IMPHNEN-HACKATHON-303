"""Tests for layered configuration loading and validation."""

from __future__ import annotations

from pathlib import Path

import pytest

from imp_hackathon.config import (
    ConfigurationError,
    load_settings,
    validate_settings,
)
from imp_hackathon.utils import project_root


def _isolated_settings(tmp_path: Path, **kwargs: object):
    """Load settings without reading a developer's local .env file."""
    return load_settings(env_file=tmp_path / "missing.env", environ={}, **kwargs)


def test_default_settings_load(tmp_path: Path) -> None:
    settings = _isolated_settings(tmp_path)

    assert settings.project.name == "IMPHNEN-HACKATHON-303"
    assert settings.paths.root == project_root()
    assert settings.paths.data == (project_root() / "data").resolve()
    assert settings.paths.workspace == (project_root() / "workspace").resolve()
    assert settings.logging.level == "INFO"
    assert settings.research.max_concurrency >= 1


def test_environment_overrides_yaml(tmp_path: Path) -> None:
    environ = {
        "NETRA_API_KEY": "test-secret-key",
        "NETRA_BASE_URL": "https://netra.example.test",
        "NETRA_MODEL": "test-model",
        "LOG_LEVEL": "debug",
        "DATABASE_URL": "sqlite:///:memory:",
    }
    settings = load_settings(env_file=tmp_path / "missing.env", environ=environ)

    assert settings.netra.api_key == "test-secret-key"
    assert settings.netra.configured is True
    assert settings.logging.level == "DEBUG"
    assert settings.database.url == "sqlite:///:memory:"
    assert "test-secret-key" not in repr(settings.netra)


def test_custom_config_directory(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "settings.yaml").write_text(
        "project:\n"
        "  name: Test Project\n"
        "  environment: test\n"
        "logging:\n"
        "  level: WARNING\n",
        encoding="utf-8",
    )

    settings = load_settings(
        config_dir=config_dir,
        env_file=tmp_path / "missing.env",
        environ={},
    )

    assert settings.project.name == "Test Project"
    assert settings.project.environment == "test"
    assert settings.logging.level == "WARNING"


def test_missing_settings_file_adds_warning(tmp_path: Path) -> None:
    settings = load_settings(
        config_dir=tmp_path / "empty-config",
        env_file=tmp_path / "missing.env",
        environ={},
    )
    assert any("Settings file not found" in warning for warning in settings.warnings)


def test_invalid_log_level_rejected(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "settings.yaml").write_text(
        "logging:\n  level: TRACE\n",
        encoding="utf-8",
    )

    with pytest.raises(ConfigurationError, match="Invalid LOG_LEVEL"):
        load_settings(config_dir=config_dir, env_file=tmp_path / "missing.env", environ={})


def test_non_mapping_section_rejected(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "settings.yaml").write_text("netra:\n  - invalid\n", encoding="utf-8")

    with pytest.raises(ConfigurationError, match="netra"):
        load_settings(config_dir=config_dir, env_file=tmp_path / "missing.env", environ={})


def test_invalid_numeric_setting_rejected(tmp_path: Path) -> None:
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    (config_dir / "settings.yaml").write_text(
        "research:\n  request_timeout_seconds: not-a-number\n",
        encoding="utf-8",
    )

    with pytest.raises(ConfigurationError, match="request_timeout_seconds"):
        load_settings(config_dir=config_dir, env_file=tmp_path / "missing.env", environ={})


def test_validate_warns_when_netra_is_unconfigured(tmp_path: Path) -> None:
    settings = _isolated_settings(tmp_path)
    warnings = validate_settings(settings)

    assert any("NETRA_API_KEY" in warning for warning in warnings)
    assert any("NETRA_BASE_URL" in warning for warning in warnings)
    assert any("NETRA_MODEL" in warning for warning in warnings)


def test_validate_warns_about_plain_http(tmp_path: Path) -> None:
    environ = {
        "NETRA_API_KEY": "key",
        "NETRA_BASE_URL": "http://netra.example.test",
        "NETRA_MODEL": "model",
    }
    settings = load_settings(env_file=tmp_path / "missing.env", environ=environ)

    warnings = validate_settings(settings)
    assert any("HTTPS" in warning for warning in warnings)


def test_validate_rejects_invalid_netra_url(tmp_path: Path) -> None:
    settings = load_settings(
        env_file=tmp_path / "missing.env",
        environ={"NETRA_BASE_URL": "netra.example.test"},
    )

    with pytest.raises(ConfigurationError, match="NETRA_BASE_URL"):
        validate_settings(settings)
