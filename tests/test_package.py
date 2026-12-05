"""Basic package metadata tests."""

from __future__ import annotations

import re

import imp_hackathon


def test_version_is_semver() -> None:
    assert re.fullmatch(r"\d+\.\d+\.\d+", imp_hackathon.__version__)
