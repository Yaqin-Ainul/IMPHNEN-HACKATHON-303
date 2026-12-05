# Research Workflow

## Purpose

This document describes the intended end-to-end workflow for
IMPHNEN-HACKATHON-303. It is a process guide, not a claim that the pipeline is
implemented. Only the foundation CLI and configuration checks exist today.

Competition-specific steps — required outputs, formats, deadlines, and
submission channels — must be verified against the official organizer handbook.
The handbook was not present when this document was written.

## Workflow at a glance

```mermaid
flowchart LR
    S0[0. Scope & authorization] --> S1[1. Discovery]
    S1 --> S2[2. Collection]
    S2 --> S3[3. Normalization]
    S3 --> S4[4. Deduplication]
    S4 --> S5[5. Verification]
    S5 --> S6[6. Classification]
    S6 --> S7[7. Infrastructure analysis]
    S7 --> S8[8. AI-assisted review]
    S8 --> S9[9. Evidence packaging]
    S9 --> S10[10. Dossier & report]
    S10 --> S11[11. Submission]
    S11 --> S12[12. Audit & retrospective]
```

## Stage details

| Stage | Input | Output | Human gate | Status |
| --- | --- | --- | --- | --- |
| 0. Scope and authorization | Competition rules, team policy | Approved scope, source list, limits | Yes | Manual |
| 1. Discovery | Approved seeds and passive sources | Candidate domains with provenance | Spot-check | Planned |
| 2. Collection | Candidate list | Raw public metadata/content | No, but monitored | Planned |
| 3. Normalization | Raw records | Canonical FQDN/apex records | No | Planned |
| 4. Deduplication | Normalized records | Unique candidates with merge notes | Review conflicts | Planned |
| 5. Verification | Unique candidates | Verified/unverified status and evidence | Yes for edge cases | Planned |
| 6. Classification | Verified records | Label, confidence, rationale | Yes | Planned |
| 7. Infrastructure analysis | Indicators from records | Correlated leads and caveats | Yes | Planned |
| 8. AI-assisted review | Prepared, minimized context | Advisory annotations | Yes | Planned |
| 9. Evidence packaging | Reviewed artifacts | Hash manifest and provenance | Yes | Planned |
| 10. Dossier/report | Evidence package | Local dossier and summary | Yes | Planned |
| 11. Submission | Approved dossier | Submission record and receipt | Yes | Planned |
| 12. Audit | All records | Integrity report and lessons learned | Yes | Planned |

## Stage 0 — Scope and authorization

Before collecting anything:

- Read the official competition handbook and confirm allowed activities.
- Define the research question and the minimum data needed.
- List approved passive sources and their terms or usage constraints.
- Set request timeouts, delays, concurrency, and retry limits.
- Define what must never be collected or stored.
- Assign a reviewer for human gates.

If the handbook is unavailable, mark competition-specific choices as **pending
verification** and avoid irreversible decisions.

## Stage 1 — Discovery

Discovery is planned, not implemented. When implemented it must:

- Use lawful, passive sources such as published lists, certificate transparency,
  or public DNS data where permitted.
- Record the source, query, timestamp, and any raw response needed to reproduce
  the result.
- Avoid intrusive scanning, brute forcing, or authentication bypass.
- Treat every candidate as unverified.

## Stage 2 — Collection

Collect only the public information needed to answer the research question.
Record HTTP metadata, page snapshots, or screenshots only where permitted and
necessary. Respect rate limits and stop on repeated errors or signs of
disruption.

Do not collect credentials, private messages, personal data, or content behind
authentication.

## Stage 3 — Normalization

Normalization should be deterministic and documented. Typical steps:

- Trim whitespace and normalize case.
- Remove default ports and fragments where appropriate.
- Decide how to handle `www`, IDN/punycode, and trailing dots.
- Separate FQDN from apex/registrable domain.
- Preserve the original value alongside the normalized value.

The exact registrable-domain rule (for example public suffix handling) is a
future design decision and must be tested.

## Stage 4 — Deduplication

Deduplication protects the team from inflated counts and duplicated effort.
Consider:

- exact duplicates after normalization,
- the same apex with different subdomains,
- shared content hashes,
- near-duplicate page templates,
- reused screenshots or redirects.

Merging records must preserve provenance and reviewer notes. Never silently
discard conflicting evidence.

## Stage 5 — Verification

Verification is non-destructive. It may check whether a site resolves, whether a
public page is reachable, and whether content matches the research question.
It must not probe for vulnerabilities, attempt logins, or alter the target.

Record:

- timestamp and observer,
- request method and final URL,
- status codes and redirects,
- relevant public content excerpts or screenshots,
- limitations (geo-blocking, CAPTCHA, downtime, ambiguity).

## Stage 6 — Classification

Classification combines human judgment with rule-based signals and, later,
advisory AI output. A label requires a rationale and evidence references.

Use the illustrative labels in `config/categories.yaml` only as a starting
vocabulary. Do not treat keyword matches as proof. A news article about
gambling, a blocking page, or an unrelated site using the word "slot" is not a
gambling website.

## Stage 7 — Infrastructure analysis

Infrastructure analysis can reveal shared hosting, certificates, nameservers,
analytics identifiers, favicon hashes, or redirect patterns. These are
**correlation leads**, not proof of common ownership or coordinated activity.

Always record alternative explanations:

- shared CDN or hosting provider,
- shared certificate authority or wildcard certificate,
- copied template used by unrelated operators,
- public analytics IDs reused by many sites,
- sinkholes, parking pages, or law-enforcement seizures.

## Stage 8 — AI-assisted review

The Netra API is required by the competition, but its official endpoint, model,
and usage rules must be verified. When integrated:

- Send only minimized, non-secret context.
- Store the model name, prompt version, timestamp, and output for audit.
- Treat output as advisory annotation.
- Require human confirmation for every final label.
- Never let AI output directly determine submission validity.

## Stage 9 — Evidence packaging

A useful evidence package includes:

- a case identifier and scope,
- source URLs and collection timestamps,
- content hashes (for example SHA-256),
- screenshots or captures with provenance,
- a manifest listing files, sizes, and hashes,
- reviewer notes and decision rationale,
- known limitations and open questions.

Keep evidence under `workspace/evidence/`. It is git-ignored by default.

## Stage 10 — Dossier and report

A dossier should separate:

1. **Observed facts** — what was seen, when, and from where.
2. **Inferences** — what the team believes and why.
3. **Uncertainty** — what could not be confirmed.
4. **Evidence index** — references to hashed artifacts.
5. **Recommended action** — for legitimate reporting or competition use.

Keep generated dossiers local under `workspace/dossiers/` unless the team
explicitly approves sharing a sanitized version.

## Stage 11 — Submission

Submission preparation is planned. See
[submission_guide.md](submission_guide.md). Competition-specific formats,
deadlines, and channels require verification against the official handbook.
A human reviewer must approve the final package.

## Stage 12 — Audit and retrospective

Before and after submission:

- Verify that every claim references evidence.
- Confirm hashes and file counts match the manifest.
- Check that no secrets, personal data, or unrelated private information leaked.
- Confirm the submission record and timestamp.
- Record lessons learned and update the methodology.

## Human review gates

At minimum, require human review for:

- scope changes and new data sources,
- ambiguous or high-impact classifications,
- infrastructure correlation claims,
- any AI-assisted label,
- evidence packaging,
- final dossier approval,
- submission.

## Failure handling

- Retry transient failures with backoff and a hard limit.
- Do not retry aggressively or repeatedly hit a failing host.
- Preserve failed requests as observations, not as proof of non-existence.
- Stop collection if a source shows signs of strain or if terms are unclear.
- Escalate suspected illegal content to the appropriate authority rather than
  interacting with it further.

## Competition-specific details requiring verification

The following are intentionally unspecified:

- official Netra endpoint, model, and quota,
- required submission format and fields,
- scoring rubric and tie-breakers,
- deadlines and submission channel,
- permitted data sources and retention rules,
- presentation or demo requirements.

Confirm each item with the organizer handbook before implementation or
submission.
