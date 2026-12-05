# Team Roles

## Purpose

This document suggests how the team can divide responsibilities for
IMPHNEN-HACKATHON-303. Roles may overlap, especially in a small hackathon team.
The goal is clear ownership, not bureaucracy.

## Role overview

| Role | Primary responsibility | Key deliverables |
| --- | --- | --- |
| Project lead / architect | Scope, priorities, architecture, integration | Architecture decisions, milestone plan, final review |
| Discovery and collection engineer | Passive source integration and data capture | Source adapters, collection logs, provenance |
| Data and normalization engineer | Normalization, deduplication, local storage | Canonical records, dedup rules, schema proposals |
| Verification and classification analyst | Non-destructive checks and content review | Verified records, labels, rationales |
| Infrastructure / threat-intelligence analyst | Indicator correlation and caveats | Infrastructure notes, correlation leads |
| AI integration engineer | Netra adapter and advisory annotations | Versioned prompts, adapter, audit fields |
| Evidence and reporting lead | Hash manifests, dossiers, report quality | Evidence packages, dossiers, summaries |
| QA and audit lead | Tests, integrity checks, review compliance | Test coverage, audit reports, fixes |
| Submission coordinator | Official-rule verification and submission tracking | Checklist, submission record, receipt |

## Responsibilities in detail

### Project lead / architect

- Owns the technical direction and keeps the scope realistic.
- Confirms that planned modules match the official competition requirements.
- Reviews cross-module interfaces and data contracts.
- Resolves conflicts between speed, quality, and safety.
- Approves final architecture and submission readiness.

### Discovery and collection engineer

- Implements approved passive discovery sources.
- Respects rate limits, terms, and the source allowlist.
- Records source, query, timestamp, and raw response references.
- Stops collection when a source is unhealthy or terms are unclear.
- Does not add scanning or exploitation features.

### Data and normalization engineer

- Defines canonical FQDN and apex-domain rules.
- Implements deterministic normalization and deduplication.
- Preserves original values and merge provenance.
- Proposes the database schema when case management begins.
- Writes tests for edge cases and portability.

### Verification and classification analyst

- Performs non-destructive verification.
- Applies the classification rubric with recorded rationale.
- Documents uncertainty and alternative explanations.
- Escalates ambiguous or high-impact cases for a second review.
- Rejects keyword-only or AI-only conclusions.

### Infrastructure / threat-intelligence analyst

- Correlates certificates, DNS, hosting, templates, and content hashes.
- Explains shared-infrastructure false positives.
- Records observation timestamps and confidence.
- Presents indicators as leads, never as ownership proof.

### AI integration engineer

- Verifies official Netra endpoint, model, and usage rules with the organizer.
- Builds an adapter with timeouts, retries, redaction, and audit logging.
- Keeps prompts versioned and inputs minimized.
- Ensures AI output is advisory and human-reviewed.
- Tests for hallucination and unsupported claims.

### Evidence and reporting lead

- Defines the evidence package and manifest format.
- Hashes artifacts and verifies integrity.
- Produces dossiers that separate facts, inferences, and uncertainty.
- Redacts secrets and personal data before sharing.
- Coordinates report review with the analyst and QA lead.

### QA and audit lead

- Maintains the test suite and CI health.
- Checks that evidence hashes, references, and review records are complete.
- Confirms that no sensitive data leaked into the repository.
- Runs pre-submission audit checks.
- Tracks corrections and lessons learned.

### Submission coordinator

- Reads the official handbook and maintains a verification checklist.
- Confirms deadlines, formats, and channels with the organizer.
- Assembles the approved package and records the submission.
- Stores receipts and follow-up correspondence locally.
- Never guesses undocumented requirements.

## RACI for key activities

R = Responsible, A = Accountable, C = Consulted, I = Informed.

| Activity | Lead | Discovery | Data | Analyst | Infra | AI | Evidence | QA | Submission |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Scope and source approval | A | R | C | C | C | C | I | C | I |
| Discovery implementation | A | R | C | I | C | I | I | C | I |
| Normalization and dedup | A | C | R | C | C | I | I | C | I |
| Verification | A | I | C | R | C | I | I | C | I |
| Classification | A | I | I | R | C | C | I | C | I |
| Infrastructure analysis | A | C | C | C | R | C | I | C | I |
| Netra integration | A | I | I | C | C | R | I | C | I |
| Evidence packaging | A | I | I | C | C | I | R | C | I |
| Dossier review | A | I | I | C | C | I | R | C | I |
| Submission | A | I | I | C | I | I | C | C | R |
| Audit | A | C | C | C | C | C | C | R | I |

## Collaboration cadence

Suggested for a short hackathon:

- **Daily stand-up (10–15 min):** progress, blockers, scope changes.
- **Midday integration check:** merge conflicts, data contracts, test health.
- **End-of-day review:** evidence quality, safety issues, next priorities.
- **Pre-submission review:** full checklist with at least two reviewers.

## Handoff standards

When handing work to another role, include:

- what was done and why,
- commands or steps to reproduce,
- input and output locations,
- known limitations and open questions,
- evidence references and hashes,
- security or privacy concerns.

## Decision log

Record important decisions in issues, pull requests, or a lightweight decision
log:

- date and participants,
- decision and rationale,
- alternatives considered,
- impact on scope, data, or safety,
- follow-up actions.

This is especially important for source approval, classification thresholds,
infrastructure correlation claims, and any competition-specific interpretation.

## Small-team fallback

If the team has fewer than five people, combine roles:

- Lead + architect + QA.
- Discovery + data + verification.
- Infrastructure + AI.
- Evidence + reporting + submission.

Even when roles are combined, keep the human review gate separate from the
person who produced the automated output where practical.
