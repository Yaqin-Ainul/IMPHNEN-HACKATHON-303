"""Tests for the foundation command-line interface."""

from __future__ import annotations

from pathlib import Path

import pytest

from imp_hackathon import __version__
from imp_hackathon import main as main_module
from imp_hackathon.config import load_settings


@pytest.fixture
def isolated_cli(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Prevent tests from reading a developer's local .env file."""

    def fake_load_settings(**kwargs: object):
        return load_settings(
            env_file=tmp_path / "missing.env",
            environ={},
            **kwargs,
        )

    monkeypatch.setattr(main_module, "load_settings", fake_load_settings)


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main_module.main(["--version"])

    assert exc_info.value.code == 0
    assert __version__ in capsys.readouterr().out


def test_no_command_prints_help(
    isolated_cli: None, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main_module.main([]) == 0
    assert "usage:" in capsys.readouterr().out.lower()


def test_info_command(isolated_cli: None, capsys: pytest.CaptureFixture[str]) -> None:
    assert main_module.main(["info"]) == 0

    output = capsys.readouterr().out
    assert "IMPHNEN-HACKATHON-303" in output
    assert "Netra ready" in output
    assert "Planned" in output


def test_check_command(isolated_cli: None, capsys: pytest.CaptureFixture[str]) -> None:
    assert main_module.main(["check"]) == 0

    output = capsys.readouterr().out
    assert "Configuration loaded" in output
    assert "NETRA_API_KEY" in output


def test_unknown_command_exits_with_error(isolated_cli: None) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main_module.main(["does-not-exist"])

    assert exc_info.value.code == 2


def test_info_with_missing_config_directory(
    isolated_cli: None, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exit_code = main_module.main(["--config-dir", str(tmp_path / "absent"), "info"])

    assert exit_code == 0
    assert "IMPHNEN-HACKATHON-303" in capsys.readouterr().out
