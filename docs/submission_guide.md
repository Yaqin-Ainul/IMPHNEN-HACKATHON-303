# Submission Guide

## Important disclaimer

This guide describes an **internal preparation process** only. It does not
define official competition requirements. The official organizer handbook was
not available when this document was created.

Do not invent or assume:

- organizer API endpoints,
- submission formats or field names,
- required file naming conventions,
- deadlines, quotas, or scoring rules,
- permitted data sources or retention requirements.

Confirm every competition-specific detail with the official handbook or the
organizer before preparing a final submission.

## Status

Submission preparation and tracking are **planned**. No submission module,
database table, or automation exists yet. This document defines the intended
human process.

## Internal submission flow

```mermaid
flowchart LR
    A[Candidate dossier] --> B[Evidence completeness check]
    B --> C[Facts / inferences / uncertainty review]
    C --> D[Privacy and security redaction]
    D --> E[Second-reviewer approval]
    E --> F[Official-requirement check]
    F --> G[Submission]
    G --> H[Record receipt and follow-up]
```

## 1. Confirm official requirements

Create a checklist from the official handbook covering:

- [ ] Eligibility and team registration.
- [ ] Submission channel and deadline (including timezone).
- [ ] Required format, schema, and file names.
- [ ] Required fields and evidence standards.
- [ ] Permitted sources and forbidden techniques.
- [ ] Rules about AI usage and disclosure.
- [ ] Data retention, privacy, and publication rules.
- [ ] Presentation, demo, or repository requirements.

If any item is unclear, ask the organizer. Record the answer and its source.

## 2. Assemble the dossier

A complete internal dossier should include:

- **Case identifier and title.**
- **Scope and research question.**
- **Method summary** with tool and configuration versions.
- **Observed facts** with source, timestamp, and evidence references.
- **Classification labels** with rationale and reviewer.
- **Infrastructure observations** with caveats.
- **AI annotations**, clearly marked advisory and linked to model/prompt
  versions.
- **Evidence manifest** listing files, sizes, and SHA-256 hashes.
- **Known limitations** and open questions.
- **Recommended action** for legitimate reporting or competition use.

Keep raw evidence and generated dossiers local under `workspace/` unless the
official rules require otherwise.

## 3. Evidence completeness check

- [ ] Every claim references at least one evidence item.
- [ ] Every evidence item has a source and collection timestamp.
- [ ] File hashes match the manifest.
- [ ] Screenshots and captures are readable and dated.
- [ ] Redirects and final URLs are recorded.
- [ ] Failed checks are recorded as failures, not as absence.
- [ ] Alternative explanations are documented.
- [ ] Review records include a reviewer role and timestamp.

## 4. Facts, inferences, and uncertainty

Reviewers should be able to tell the difference between:

1. What was directly observed.
2. What the team concludes from those observations.
3. What remains unknown or unverified.

Avoid confident language where evidence is weak. "Inconclusive" is an acceptable
and useful outcome.

## 5. Privacy and security redaction

Before sharing anything outside the team:

- Remove API keys, tokens, cookies, and session identifiers.
- Remove personal data not necessary for the research question.
- Redact unrelated third-party information.
- Check screenshots for browser tabs, notifications, account names, or local
  file paths.
- Confirm no private evidence, raw datasets, or local database files are
  included.
- Verify the final archive's file list and hashes.

## 6. Second-reviewer approval

At least one reviewer who did not produce the automated output should confirm:

- evidence supports the claims,
- classification rationale is sound,
- infrastructure claims are appropriately hedged,
- AI output is marked advisory,
- no prohibited or sensitive material is included.

Record the approval in the case workspace.

## 7. Official-requirement check

Re-read the official checklist immediately before submission. Requirements may
have been updated. Confirm:

- [ ] Format matches the current official specification.
- [ ] Deadline is still valid.
- [ ] Submission channel is the official one.
- [ ] Team identity and registration details are correct.
- [ ] Any required disclosures are included.

## 8. Submission record

Create a local record under `workspace/submissions/` (git-ignored) containing:

```text
Submission ID (internal):
Case ID(s):
Date and time (UTC):
Official channel:
Package file name:
Package SHA-256:
Submitted by:
Approved by:
Receipt or confirmation reference:
Follow-up actions:
Notes:
```

Do not store credentials or unnecessary personal data in the record.

## 9. Post-submission

- Save the confirmation or receipt.
- Record any organizer feedback.
- Correct errors transparently; do not silently overwrite records.
- Run a short retrospective: what worked, what was ambiguous, what to improve.
- Update the methodology or checklist if the official requirements change.

## 10. Stop conditions

Pause and escalate if:

- the official requirements conflict with the team's understanding,
- evidence is insufficient or contradictory,
- private or sensitive data may have been included,
- AI output is the only support for a claim,
- a source's terms or legality are unclear,
- the submission deadline or channel cannot be verified.

## What not to do

- Do not fabricate evidence, indicators, or ownership claims.
- Do not submit raw private evidence unless explicitly required and permitted.
- Do not include secrets or personal data.
- Do not let AI automatically decide what is submitted.
- Do not guess undocumented organizer endpoints or formats.
- Do not publish sensitive findings without review.
