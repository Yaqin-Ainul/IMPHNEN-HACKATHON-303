# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Nothing yet. Future work will be documented here before release.

## [0.1.0] - 2026-12-05

### Added

- Initial repository foundation for IMPHNEN-HACKATHON-303.
- Python `src/` package with configuration, logging, utilities, and a CLI.
- `imp303 info` and `imp303 check` foundation commands.
- Layered configuration from defaults, `config/settings.yaml`, environment
  variables, and an optional `.env` file.
- Safe configuration templates for settings, illustrative keywords, and
  classification categories.
- Placeholder SQLite schema file for future case-management work.
- Data and workspace directory layout with `.gitkeep` files.
- Documentation for architecture, workflow, methodology, team roles, and the
  submission process.
- MIT License template.
- GitHub issue templates, pull request template, and a cross-platform test
  workflow.
- Test suite covering configuration, utilities, CLI behavior, and package
  metadata.

### Security

- Secrets are excluded from configuration representations.
- `.gitignore` excludes `.env`, raw datasets, local databases, evidence,
  generated reports, screenshots, logs, and build artifacts.
- Project documentation limits the scope to passive, non-destructive research.
