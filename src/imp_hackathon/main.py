"""Command-line entry point for the IMPHNEN-HACKATHON-303 foundation.

Only foundation commands are available. Discovery, verification, evidence, and
reporting commands will be added as those modules are implemented.
"""

from __future__ import annotations

import argparse
import platform
import sys
from collections.abc import Sequence

from . import __version__
from .config import ConfigurationError, Settings, load_settings, validate_settings
from .logger import configure_logging, get_logger


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser for the ``imp303`` command."""
    parser = argparse.ArgumentParser(
        prog="imp303",
        description=(
            "IMPHNEN-HACKATHON-303 research platform foundation. "
            "This CLI currently exposes configuration and readiness checks only."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument(
        "--config-dir",
        metavar="PATH",
        help="Directory containing settings.yaml (default: <project-root>/config).",
    )

    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")
    subparsers.add_parser("info", help="Show project, runtime, and configuration paths.")
    subparsers.add_parser("check", help="Validate configuration and report readiness.")
    return parser


def _load(args: argparse.Namespace) -> Settings:
    return load_settings(config_dir=args.config_dir)


def _configure(settings: Settings) -> None:
    configure_logging(
        level=settings.logging.level,
        log_file=settings.logging.file,
        log_format=settings.logging.format,
    )


def _run_info(args: argparse.Namespace) -> int:
    try:
        settings = _load(args)
        _configure(settings)
    except (ConfigurationError, ValueError) as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    print(f"{settings.project.name} {__version__}")
    print(f"Environment : {settings.project.environment}")
    print(f"Python      : {platform.python_version()} ({platform.system()})")
    print(f"Project root: {settings.paths.root}")
    print(f"Config dir  : {settings.paths.config}")
    print(f"Data dir    : {settings.paths.data}")
    print(f"Workspace   : {settings.paths.workspace}")
    print(f"Database    : {settings.database.url}")
    print(f"Netra ready : {'yes' if settings.netra.configured else 'no (configure .env)'}")
    print("Implemented : project foundation (CLI, configuration, logging, utilities)")
    print("Planned     : see README.md and docs/architecture.md")
    return 0


def _run_check(args: argparse.Namespace) -> int:
    try:
        settings = _load(args)
        warnings = validate_settings(settings)
        _configure(settings)
    except (ConfigurationError, ValueError) as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    logger = get_logger("main")
    logger.debug("Configuration loaded from %s", settings.paths.config)

    if warnings:
        print("Configuration loaded with warnings:")
        for warning in warnings:
            print(f"  - {warning}")
    else:
        print("Configuration loaded successfully; no warnings.")
    print(f"Config dir: {settings.paths.config}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0
    if args.command == "info":
        return _run_info(args)
    if args.command == "check":
        return _run_check(args)

    parser.error(f"Unknown command: {args.command}")
    return 2
