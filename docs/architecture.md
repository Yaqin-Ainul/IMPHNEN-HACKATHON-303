# Architecture

## Status and scope

This document describes the **intended architecture** of
IMPHNEN-HACKATHON-303. Only the foundation is implemented:

- package layout and entry points,
- layered configuration,
- centralized logging,
- reusable utilities,
- documentation and CI.

All research modules described below are **planned**. The architecture is a
guide for future work, not a claim that the features exist.

## Design goals

1. **Local-first and portable.** The project must run on Windows and Linux
   without proprietary services. Local files and SQLite are the default.
2. **Modular monolith.** Start with one Python package and clear modules; split
   into services only if scale or isolation requires it.
3. **CLI-first.** The CLI is the primary interface. Future dashboards or APIs
   should call the same application services, not duplicate logic.
4. **Human-in-the-loop.** Automated output is a lead. Verification, final
   classification, and submission require human review.
5. **Evidence integrity.** Every important artifact should be traceable to its
   source, collection time, tool version, and content hash.
6. **Safe by default.** Passive collection, conservative rate limits, data
   minimization, and no destructive behavior.
7. **Configuration over hardcoding.** Endpoints, paths, and thresholds live in
   configuration. Secrets live only in environment variables.
8. **Idempotent and reproducible.** Re-running a stage should not silently
   duplicate records or corrupt evidence.

## System context

```mermaid
flowchart TB
    Organizer[Official organizer docs / handbook] --> Team[Research team]
    Team --> CLI[imp303 CLI]
    CLI --> Pipeline[Research pipeline]
    Pipeline --> Sources[Lawful public OSINT sources]
    Pipeline --> Netra[Official Netra API]
    Pipeline --> Local[(Local data + case workspace)]
    Local --> Dossier[Dossiers and reports]
    Dossier --> Reports[Legitimate abuse reporting]
    Dossier --> Submission[Competition submission]
```

The organizer handbook is the authoritative source for competition-specific
requirements. This repository does not invent organizer APIs, endpoints, data
formats, or rules. The handbook was not available when the foundation was
created, so those details remain **unverified** and must be confirmed.

## Logical layers

### 1. Interface layer (partially implemented)

- `src/imp_hackathon/main.py`: argument parsing and command dispatch.
- `src/imp_hackathon/__main__.py`: `python -m imp_hackathon` support.
- Console script: `imp303` (defined in `pyproject.toml`).

Future commands should be thin wrappers that validate input and call
application services. They should not contain research logic.

### 2. Application layer (planned)

Application services coordinate use cases such as "collect and normalize a
batch", "verify a candidate", or "assemble a dossier". They own transactions,
progress reporting, and policy checks. Planned names are illustrative:

- `discovery/`
- `collection/`
- `normalization/`
- `verification/`
- `classification/`
- `infrastructure/`
- `ai/`
- `evidence/`
- `reporting/`
- `submission/`
- `audit/`

### 3. Domain layer (planned)

Pure data structures and rules that do not perform I/O:

- domain and FQDN value objects,
- normalization and deduplication rules,
- evidence-strength rules,
- classification labels and review states,
- submission state transitions.

The existing `config/categories.yaml` and `config/keywords.yaml` are
**illustrative placeholders**, not an official taxonomy or a validated rule set.

### 4. Infrastructure layer (foundation only)

- Configuration loader: `config.py`.
- Logging: `logger.py`.
- Filesystem helpers and hashing: `utils.py`.
- Storage: local files under `data/`, `workspace/`, and `database/`.
- External integrations: planned Netra adapter and lawful OSINT sources.

## Planned component responsibilities

| Component | Responsibility | Key constraints |
| --- | --- | --- |
| Discovery | Find candidate domains from permitted passive sources | No scanning, exploitation, or bypassing access controls |
| Collection | Record public content and metadata | Rate limits, robots/terms awareness, minimal data |
| Normalization | Canonicalize FQDNs, apex domains, URLs, timestamps | Deterministic, testable, documented rules |
| Deduplication | Detect exact and near duplicates | Preserve provenance; do not merge evidence silently |
| Verification | Non-destructive checks of liveness and relevance | Polite requests, bounded retries, no intrusive probes |
| Classification | Rule/signal-based and AI-assisted labels | Human review; AI advisory only |
| Infrastructure | Correlate certificates, DNS, hosting, artifacts | Indicators are leads, not ownership proof |
| Evidence | Hash, store, and manifest artifacts | Immutability, provenance, access control |
| Reporting | Build dossiers and human-readable reports | Separate facts, inferences, and uncertainty |
| Submission | Assemble and track submissions | Verify official rules; human approval |
| Audit | Validate integrity and review state | Detect missing hashes, stale reviews, silent edits |

## Data flow and storage

```text
data/input/       local starting lists or seeds
    ↓
data/raw/         as-collected records and artifacts (git-ignored)
    ↓
data/processed/   normalized and deduplicated records (git-ignored)
    ↓
data/validated/   human-reviewed records (git-ignored)
    ↓
workspace/cases/  case working state (git-ignored)
    ↓
workspace/dossiers/  generated reports (git-ignored)
    ↓
workspace/submissions/  submission records (git-ignored)
```

Rules:

- Raw and processed data are not committed.
- Evidence lives under `workspace/evidence/` and is never committed by default.
- `database/schema.sql` is a placeholder. The database schema will expand when
  case management and submission modules are implemented.
- SQLite is acceptable for local development. Relative SQLite paths resolve
  from the process working directory, so run commands from the repository root
  or use an absolute path.
- File names and paths must be portable across Windows and Linux.

## Integration boundaries

### Netra API

- The official endpoint, model, authentication scheme, request format, and
  usage limits must come from organizer documentation.
- `NETRA_BASE_URL`, `NETRA_MODEL`, and `NETRA_API_KEY` are configuration
  placeholders. Missing values are warnings, not foundation failures.
- The adapter should isolate retries, timeouts, logging redaction, and response
  validation.
- Do not log prompts or responses containing secrets or private evidence.
- AI output is advisory. It cannot approve or reject a submission automatically.

### OSINT sources

- Prefer official or well-documented public sources.
- Respect terms, rate limits, and applicable law.
- Record the source, query, timestamp, and transformation for reproducibility.
- Do not use stolen data, leaked credentials, or private account access.

## Security architecture

The project is designed for passive research. The architecture should make
abuse difficult:

- Network access is explicit and confined to approved adapters.
- Rate limits and timeouts are configuration defaults, not afterthoughts.
- Destructive verbs (exploit, brute force, flood, deface, upload) are out of
  scope and should not appear in command names or documentation as features.
- Secrets are environment-only and excluded from `repr` output.
- Evidence access is local and permission-controlled by the operating system.
- Reports distinguish observed facts, inferences, and open questions.

## Non-goals

- Offensive exploitation or vulnerability weaponization.
- Automated mass scanning or denial-of-service behavior.
- Authentication bypass or credential collection.
- Automatic final classification or submission without human review.
- A definitive legal determination about a site or operator.
- A production-scale distributed system during the hackathon.

## Evolution plan

1. Define data contracts and storage schema for cases and evidence.
2. Implement normalization and deduplication with strong tests.
3. Add one passive discovery source and one non-destructive verification check.
4. Add evidence hashing and a manifest format.
5. Integrate the Netra API behind an adapter once official details are verified.
6. Build reporting and submission tracking with human approval gates.
7. Add audit checks and reproducibility tests.

Each step should keep the CLI responsive, the configuration layered, and the
documentation honest about what is implemented.
