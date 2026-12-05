"""IMPHNEN-HACKATHON-303 research platform foundation.

This package currently provides configuration loading, centralized logging,
reusable utilities, and a small command-line interface. Domain discovery and
other research modules are planned but intentionally not implemented yet.
"""

from __future__ import annotations

import logging

__version__ = "0.1.0"

# Library users should not receive output unless they configure logging.
logging.getLogger("imp_hackathon").addHandler(logging.NullHandler())

__all__ = ["__version__"]
