# Contributing to IMPHNEN-HACKATHON-303

Thank you for contributing to this research project. The work involves
sensitive data and third-party systems, so technical quality and ethical
discipline matter equally.

## Before you start

1. Read the [README](README.md), especially the security and ethical sections.
2. Read [docs/architecture.md](docs/architecture.md) and
   [docs/methodology.md](docs/methodology.md).
3. Check existing issues and pull requests to avoid duplicate work.
4. For competition-specific behavior, confirm requirements against the official
   organizer handbook. Do not invent endpoints, rules, or submission formats.

## Development setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
cp .env.example .env   # Windows: Copy-Item .env.example .env
```

Never commit `.env` or any real credential.

## Branching and commits

- Create a topic branch from the default branch:
  `feature/<short-name>`, `fix/<short-name>`, or `docs/<short-name>`.
- Keep commits focused and messages descriptive. Conventional Commits are
  welcome but not mandatory, for example:
  - `feat(config): add layered settings loader`
  - `docs(methodology): clarify indicator limitations`
  - `fix(cli): handle missing settings directory`
- Rebase or merge the default branch locally before opening a pull request.
- Do not commit generated reports, raw datasets, evidence, or screenshots.

## Code style

- Target Python 3.11+.
- Use type hints for public functions and clear docstrings.
- Keep modules focused; do not put feature logic in `main.py`.
- Use `pathlib` and relative, portable paths.
- Avoid hidden global state and unnecessary abstraction.
- Prefer standard-library solutions; add a dependency only when justified.
- Run the checks before pushing:

```bash
python -m ruff check src tests
python -m pytest
```

## What to include in a pull request

- A short description of the problem and the change.
- The security/ethical impact, especially for anything that touches networks,
  evidence, or personal data.
- Tests for new behavior or bug fixes.
- Documentation updates when behavior, setup, or configuration changes.
- A `CHANGELOG.md` entry under `[Unreleased]` for user-visible changes.
- Confirmation that no secrets, datasets, evidence, or private information are
  included.

Use [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md).

## Data and evidence rules

- Raw datasets and evidence stay local; `.gitignore` excludes them by default.
- If you need a new sample fixture, use synthetic or clearly non-sensitive data
  and place it under `tests/` with a comment explaining its origin.
- Do not upload private evidence to external services, including AI APIs,
  unless the organizer's terms and applicable law explicitly allow it.
- Hash files before and after handling when evidence integrity matters.
- Treat indicators as leads, not proof of ownership or wrongdoing.

## Security and ethical requirements

Contributions must not add:

- Unauthorized exploitation or remote code execution.
- Defacement, denial of service, or service disruption.
- Credential theft or unauthorized account access.
- Destructive actions.
- Automatic final classification or submission decisions without human review.

Use rate limits, minimal collection, and an auditable rationale. If a proposed
feature is ambiguous, open an issue and ask for review before implementing it.

## Reporting bugs and requesting features

Use the issue templates in `.github/ISSUE_TEMPLATE/`. For sensitive security
reports, contact the maintainers privately instead of filing a public issue with
exploit details or personal data.

## Documentation changes

Documentation is part of the deliverable. When you change the architecture,
workflow, or data handling, update the relevant document in `docs/` and keep
implemented-versus-planned status accurate.

## Review expectations

- At least one other contributor reviews non-trivial changes.
- Reviewers check correctness, tests, security implications, and whether the
  change stays within the project's passive-research scope.
- Address review comments or explain why a suggestion is out of scope.
