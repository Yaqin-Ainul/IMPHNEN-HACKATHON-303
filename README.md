# IMPHNEN-HACKATHON-303

**Web Judol Research & Intelligence Platform — project foundation**

IMPHNEN-HACKATHON-303 is a Python-based cybersecurity research project for the
IMPHNEN Hackathon 303. The competition theme is **WEB JUDOL** (online gambling
websites). The project is intended to support an end-to-end, evidence-driven
research workflow: discovering candidate domains, normalizing and verifying
them, classifying content, analyzing infrastructure indicators, documenting
evidence, and preparing submissions.

> **Current status: foundation only.** This repository does not yet implement
> domain discovery, crawling, classification, AI integration, evidence
> automation, or report generation. It provides the project structure,
> configuration, logging, utilities, CLI foundation, documentation, and tests
> needed to build those modules safely.

---

## Table of contents

- [Project overview](#project-overview)
- [Objectives](#objectives)
- [Planned capabilities](#planned-capabilities)
- [Architecture overview](#architecture-overview)
- [Directory structure](#directory-structure)
- [Installation](#installation)
- [Environment configuration](#environment-configuration)
- [Running the project](#running-the-project)
- [Running tests](#running-tests)
- [Development roadmap](#development-roadmap)
- [Security and ethical considerations](#security-and-ethical-considerations)
- [Team collaboration](#team-collaboration)
- [License](#license)

---

## Project overview

Online gambling ("judol") sites frequently rotate domains, reuse hosting and
certificate infrastructure, clone page templates, and distribute traffic across
large affiliate networks. Researching them requires more than a domain list:
it requires a repeatable process with clear evidence handling, human review,
and an audit trail.

This project is designed as a modular, local-first research platform. The
foundation establishes:

- A portable Python package using the `src/` layout.
- Layered configuration from safe defaults, YAML, environment variables, and
  `.env` files.
- Centralized logging and small reusable utilities.
- A minimal CLI (`imp303`) with `info` and `check` commands.
- Documentation of the intended architecture, workflow, methodology, team
  roles, and submission process.
- Guardrails for responsible, passive, non-destructive research.

The project is **not** an exploitation toolkit. It must not be used for
unauthorized access, disruption, credential theft, or any destructive activity.

---

## Objectives

1. Build a reproducible pipeline for domain discovery and collection using
   legitimate, passive OSINT sources.
2. Normalize and deduplicate domains and related indicators.
3. Verify candidates with non-destructive, rate-limited checks.
4. Classify gambling-related content with context, corroboration, and human
   review.
5. Analyze infrastructure indicators such as certificates, hosting, nameservers,
   and shared artifacts — treating them as leads, not proof of ownership.
6. Use the officially required **Netra API** for advisory AI-assisted analysis,
   only after the official endpoint, model, and usage rules are verified.
7. Preserve evidence integrity through hashes, manifests, timestamps, and
   review records.
8. Generate dossiers and reports suitable for legitimate abuse reporting and
   competition submission.
9. Track submissions and maintain an audit trail.
10. Keep the process ethical, lawful, documented, and reviewable.

---

## Planned capabilities

The following table separates what exists today from what is planned. Planned
items are **not implemented** and should not be described as working features.

| Capability | Status | Notes |
| --- | --- | --- |
| Repository foundation | **Implemented** | Package layout, docs, config templates, CI, tests |
| Layered configuration loader | **Implemented** | YAML + environment + `.env`, safe YAML parsing |
| Centralized logging | **Implemented** | Console and optional file handler |
| Utility helpers | **Implemented** | Paths, YAML, hashing, timestamps, secret masking |
| CLI foundation | **Implemented** | `imp303 info`, `imp303 check` |
| Domain discovery | Planned | Passive OSINT only; no engine yet |
| Collection and normalization | Planned | Input/raw/processed data flow reserved |
| Duplicate detection | Planned | Exact and near-duplicate strategy TBD |
| Domain verification | Planned | Non-destructive, rate-limited checks |
| Content classification | Planned | Human-reviewed; AI advisory only |
| Infrastructure/indicator analysis | Planned | Indicators are leads, not conclusions |
| Netra API integration | Planned | Official endpoint/model must be verified |
| Evidence management | Planned | Hash manifests and chain-of-custody TBD |
| Dossier/report generation | Planned | Local, versioned outputs |
| Submission tracking | Planned | Competition rules require verification |
| Audit and integrity validation | Planned | Event log and review records TBD |
| Database schema | Placeholder | See `database/schema.sql` |
| Web dashboard | Not planned yet | CLI-first project |

---

## Architecture overview

The intended architecture is a **modular monolith**: one Python package with
clear component boundaries, a CLI-first interface, and local storage. This keeps
the hackathon build simple while allowing future modules to be added without
rewriting the foundation.

```mermaid
flowchart LR
    A[CLI / future interfaces] --> B[Application services]
    B --> C[Discovery]
    B --> D[Collection & normalization]
    B --> E[Verification]
    B --> F[Classification]
    B --> G[Infrastructure analysis]
    B --> H[Evidence & reporting]
    B --> I[Submission tracking]
    D --> J[(Local data store)]
    H --> K[(Case workspace)]
    F --> L[Netra API adapter]
    G --> L
    L --> M[Official Netra API]
```

### Foundation layers (implemented)

| Layer | Location | Responsibility |
| --- | --- | --- |
| Package entry points | `src/imp_hackathon/main.py`, `__main__.py` | CLI parsing and command dispatch |
| Configuration | `src/imp_hackathon/config.py` | Layered, type-hinted, secret-aware settings |
| Logging | `src/imp_hackathon/logger.py` | Idempotent centralized logging |
| Utilities | `src/imp_hackathon/utils.py` | Portable paths, YAML loading, hashing, masking |
| Configuration templates | `config/*.yaml` | Safe non-secret defaults and illustrative vocabularies |
| Storage placeholders | `data/`, `workspace/`, `database/` | Reserved, git-ignored local areas |
| Quality gates | `tests/`, `.github/workflows/` | Tests, linting, cross-platform CI |

### Planned module boundaries

Future implementation should add focused modules rather than filling `main.py`
with logic:

```text
src/imp_hackathon/
├── discovery/        # Passive candidate domain discovery
├── collection/       # Fetching and recording permitted public data
├── normalization/    # FQDN/apex normalization and deduplication
├── verification/     # Non-destructive verification checks
├── classification/   # Rules, signals, and human review workflow
├── infrastructure/   # Certificate, DNS, hosting, and artifact analysis
├── ai/               # Netra API adapter and prompt/response handling
├── evidence/         # Hashing, manifests, and chain-of-custody
├── reporting/        # Dossiers and report generation
├── submission/       # Submission preparation and tracking
└── audit/            # Integrity checks and audit events
```

These directories do not exist yet. Do not create placeholder modules for
features that are not being worked on.

See [docs/architecture.md](docs/architecture.md) for design principles and
non-goals, and [docs/workflow.md](docs/workflow.md) for the intended end-to-end
research process.

---

## Directory structure

```text
IMPHNEN-HACKATHON-303/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── tests.yml
├── config/
│   ├── categories.yaml
│   ├── keywords.yaml
│   └── settings.yaml
├── data/
│   ├── input/             # Local input lists (ignored except .gitkeep)
│   ├── raw/               # Raw collected data (ignored)
│   ├── processed/         # Normalized data (ignored)
│   ├── validated/         # Human-reviewed data (ignored)
│   └── reference/         # Reference material (ignored by default)
├── database/
│   └── schema.sql         # Initial placeholder; expands with case management
├── docs/
│   ├── architecture.md
│   ├── methodology.md
│   ├── submission_guide.md
│   ├── team_roles.md
│   └── workflow.md
├── scripts/               # Future operational scripts
├── src/
│   └── imp_hackathon/
│       ├── __init__.py
│       ├── __main__.py
│       ├── config.py
│       ├── logger.py
│       ├── main.py
│       └── utils.py
├── tests/
│   ├── test_cli.py
│   ├── test_config.py
│   ├── test_package.py
│   └── test_utils.py
├── workspace/
│   ├── cases/             # Per-case working files (ignored)
│   ├── evidence/          # Private evidence (ignored)
│   ├── dossiers/          # Generated dossiers (ignored)
│   └── submissions/       # Submission records (ignored)
├── .env.example
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── pyproject.toml
└── requirements.txt
```

### Local datasets at the repository root

The working directory may contain local CSV datasets such as `domains.csv`,
`domain_indicators.csv`, and `syndicates.csv`. They are treated as **local raw
research data**, are excluded by `.gitignore`, and must not be committed,
uploaded, or shared without an explicit, lawful review. Move them under
`data/raw/` locally if that fits the team workflow; do not commit them.

---

## Installation

### Prerequisites

- Python 3.11 or newer (CI covers 3.11 and 3.12)
- Git
- A POSIX shell or Windows PowerShell

### 1. Clone and enter the repository

```bash
git clone <REPOSITORY_URL>
cd IMPHNEN-HACKATHON-303
```

If the repository is already present locally, enter its directory instead.

### 2. Create a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Editable install with development tools (recommended for contributors):

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Runtime-only editable install:

```bash
pip install -e .
```

For environments that install the dependency manifest separately, install the
listed runtime libraries and then the package without resolving dependencies
again:

```bash
pip install -r requirements.txt
pip install -e . --no-deps
```

### 4. Verify the installation

```bash
imp303 --version
imp303 info
imp303 check
```

The package can also be invoked without the console script:

```bash
python -m imp_hackathon --help
```

---

## Environment configuration

Copy the template and fill in local values:

Windows:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Never commit `.env`. It is ignored by Git.

| Variable | Required now? | Purpose |
| --- | --- | --- |
| `NETRA_API_KEY` | Only for future AI analysis | Secret key for the official Netra API |
| `NETRA_BASE_URL` | Only for future AI analysis | Official endpoint; **verify in organizer docs** |
| `NETRA_MODEL` | Only for future AI analysis | Official model name; **verify in organizer docs** |
| `LOG_LEVEL` | No | `DEBUG`, `INFO`, `WARNING`, `ERROR`, or `CRITICAL` |
| `DATABASE_URL` | No | Local database URL; SQLite by default |

The `.env.example` values are placeholders, not working credentials. The
project does **not** invent or assume Netra endpoints. Competition-specific
requirements must be checked against the official handbook.

Non-secret settings live in `config/settings.yaml`. Relative paths are resolved
from the repository root.

---

## Running the project

The current CLI only exposes foundation commands.

```bash
# Show available commands
imp303 --help

# Show project, runtime, and configuration paths
imp303 info

# Validate configuration and list non-fatal warnings
imp303 check

# Use an alternative configuration directory
imp303 --config-dir config info
```

`imp303 check` is expected to warn that Netra credentials are missing until the
AI-analysis phase is implemented and configured. Missing credentials do not
prevent the foundation from running.

---

## Running tests

Run the test suite:

```bash
python -m pytest
```

Run linting:

```bash
python -m ruff check src tests
```

The CI workflow in `.github/workflows/tests.yml` runs linting and tests on
Ubuntu and Windows for supported Python versions.

> Test results should be reported only after they have actually been executed.

---

## Development roadmap

| Phase | Focus | Status |
| --- | --- | --- |
| 0 | Repository foundation, configuration, logging, CLI, docs, CI | **Complete** |
| 1 | Data contracts, normalization rules, local schema design | Planned |
| 2 | Passive domain discovery and collection with rate limits | Planned |
| 3 | Deduplication and candidate verification workflow | Planned |
| 4 | Content classification with human review | Planned |
| 5 | Infrastructure/indicator analysis and correlation | Planned |
| 6 | Netra API integration (official docs required) | Planned |
| 7 | Evidence manifests, dossiers, and report generation | Planned |
| 8 | Submission preparation and tracking | Planned |
| 9 | Audit, integrity validation, and reproducibility | Planned |

Each phase should add tests, update documentation, and preserve the security
and ethical constraints below. Do not implement later phases prematurely.

---

## Security and ethical considerations

This project is for **passive research, OSINT, non-destructive verification,
evidence documentation, and legitimate abuse reporting**.

### Allowed scope

- Reviewing publicly accessible information.
- Passive DNS, certificate transparency, and other lawful OSINT sources.
- Rate-limited, polite requests to public endpoints where permitted.
- Recording evidence with hashes, timestamps, and provenance.
- Producing reports for legitimate reporting and competition purposes.

### Explicitly prohibited

- Unauthorized exploitation or vulnerability abuse.
- Remote code execution against third-party websites.
- Defacement or alteration of third-party systems.
- DDoS, load testing, or any service disruption.
- Credential theft, phishing, or unauthorized account access.
- Bypassing authentication, paywalls, or access controls.
- Destructive actions against any system or data.

### Handling collected information

- Use conservative rate limits and respect `robots.txt`, terms, and applicable
  law where relevant.
- Minimize collection to what is necessary for the research question.
- Keep raw datasets and private evidence local; never commit them.
- Do not publish personal data, credentials, or sensitive screenshots.
- Treat infrastructure indicators (IPs, certificates, favicon hashes, analytics
  IDs, nameservers) as **leads**, not conclusive proof of common ownership.
- Record uncertainty and alternative explanations.

### AI-assisted analysis

- AI classification is **advisory only**.
- AI output must never automatically determine final submission validity.
- A human reviewer must examine evidence and record a rationale.
- Do not send secrets, private evidence, or personal data to external APIs
  unless the organizer's terms and applicable law clearly permit it.

### Secrets

- Never hardcode API keys or credentials.
- Never commit `.env`, keys, tokens, or private evidence.
- Rotate any credential that is accidentally exposed.

If you discover a security issue in this project, report it privately to the
team maintainers rather than opening a public issue with sensitive details.

---

## Team collaboration

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
- Use the GitHub issue and pull request templates.
- Keep changes focused; one logical change per pull request.
- Add or update tests for behavior changes.
- Update documentation and `CHANGELOG.md` when behavior or setup changes.
- Never commit datasets, evidence, screenshots, `.env` files, or credentials.
- Discuss competition-specific requirements against the official handbook; do
  not guess organizer APIs, formats, or rules.
- Prefer clear, reviewed code over premature abstraction.

Suggested role ownership is described in
[docs/team_roles.md](docs/team_roles.md).

---

## License

This project is released under the MIT License. See [LICENSE](LICENSE). The
copyright holder placeholder must be replaced by the team before public
distribution.
