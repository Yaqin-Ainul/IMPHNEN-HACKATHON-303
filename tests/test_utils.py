"""Tests for reusable utility helpers."""

from __future__ import annotations

from pathlib import Path

import pytest

from imp_hackathon.utils import (
    ensure_directory,
    load_yaml_mapping,
    mask_secret,
    project_root,
    sha256_file,
    sha256_text,
    utc_now_iso,
)


def test_project_root_contains_pyproject() -> None:
    root = project_root()
    assert (root / "pyproject.toml").is_file()
    assert (root / "src" / "imp_hackathon").is_dir()


def test_ensure_directory_creates_nested_path(tmp_path: Path) -> None:
    target = tmp_path / "a" / "b" / "c"
    assert not target.exists()

    result = ensure_directory(target)

    assert result == target
    assert target.is_dir()


def test_load_yaml_mapping_returns_dict(tmp_path: Path) -> None:
    path = tmp_path / "sample.yaml"
    path.write_text("name: example\nitems:\n  - one\n", encoding="utf-8")

    assert load_yaml_mapping(path) == {"name": "example", "items": ["one"]}


def test_load_yaml_mapping_rejects_non_mapping(tmp_path: Path) -> None:
    path = tmp_path / "list.yaml"
    path.write_text("- one\n- two\n", encoding="utf-8")

    with pytest.raises(ValueError, match="must be a mapping"):
        load_yaml_mapping(path)


def test_load_yaml_mapping_rejects_invalid_yaml(tmp_path: Path) -> None:
    path = tmp_path / "broken.yaml"
    path.write_text("key: [unclosed\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid YAML"):
        load_yaml_mapping(path)


def test_load_yaml_mapping_raises_for_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_yaml_mapping(tmp_path / "missing.yaml")


def test_sha256_helpers(tmp_path: Path) -> None:
    assert sha256_text("abc") == (
        "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )

    path = tmp_path / "payload.txt"
    path.write_bytes(b"abc")
    assert sha256_file(path) == sha256_text("abc")


def test_sha256_file_rejects_bad_chunk_size(tmp_path: Path) -> None:
    path = tmp_path / "payload.txt"
    path.write_bytes(b"abc")

    with pytest.raises(ValueError, match="chunk_size"):
        sha256_file(path, chunk_size=0)


def test_utc_now_iso_uses_utc_suffix() -> None:
    timestamp = utc_now_iso()
    assert timestamp.endswith("Z")
    assert "T" in timestamp


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "<not set>"),
        ("", "<not set>"),
        ("abcd", "***"),
        ("super-secret-key", "***-key"),
    ],
)
def test_mask_secret(value: str | None, expected: str) -> None:
    assert mask_secret(value) == expected


def test_mask_secret_rejects_negative_visibility() -> None:
    with pytest.raises(ValueError, match="visible_chars"):
        mask_secret("secret", visible_chars=-1)
