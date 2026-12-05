# Methodology

## Purpose

This document defines the research principles and analytical standards for
IMPHNEN-HACKATHON-303. It describes how future modules should reason about
domains, content, infrastructure, and evidence.

It does not define official competition rules. Verify those in the organizer
handbook. The handbook was not available when this foundation was created.

## Core principles

1. **Observe before concluding.** A single signal is a lead, not a verdict.
2. **Separate facts from inferences.** Reports must make the distinction clear.
3. **Corroborate independently.** Prefer multiple independent signals over
   repeated copies of the same claim.
4. **Record uncertainty.** Unknown, unavailable, and ambiguous results are valid
   findings.
5. **Human review is mandatory.** AI and rules assist; people decide.
6. **Minimize data.** Collect what is necessary and nothing more.
7. **Stay non-destructive.** No exploitation, disruption, or unauthorized access.
8. **Preserve provenance.** Every artifact needs a source and a timestamp.

## Definitions

| Term | Meaning in this project |
| --- | --- |
| FQDN | Fully qualified domain name, for example `sub.example.com` |
| Apex domain | The registrable domain portion, for example `example.com` (exact public-suffix handling TBD) |
| Candidate | A domain or record that has not been verified |
| Verified | Checked against public evidence with a recorded method and timestamp |
| Indicator | An observable such as an IP, certificate hash, nameserver, or content hash |
| Cluster/syndicate | An analytical grouping of related observations, not a legal finding |
| Label | A reviewed classification such as gambling-related or inconclusive |
| Evidence package | Hashed artifacts plus provenance, manifest, and review notes |

The local datasets use the term "syndicate." In this project it should be read as
an analytical cluster label. It is not proof of a single owner, criminal
association, or legal responsibility.

## Evidence hierarchy

Use the weakest sufficient claim that the evidence supports.

| Level | Description | Typical use |
| --- | --- | --- |
| Observation | A raw record: URL, timestamp, status code, hash | Collection log |
| Indicator | A derived feature such as a certificate hash or nameserver | Lead generation |
| Corroboration | Multiple independent observations agree | Strengthened finding |
| Reviewed finding | A human examined the evidence and recorded a rationale | Reportable claim |
| Legal/official finding | Determined by an authorized body | Outside this project's scope |

Indicators must never be presented as conclusive proof of common ownership.
Shared infrastructure is common among legitimate and illegitimate sites alike.

## Discovery methodology

Discovery is planned. When implemented, prefer:

- published or official datasets provided for the competition,
- certificate transparency logs where permitted,
- passive DNS sources with clear terms,
- public search results used conservatively,
- redirects or links observed from already-reviewed pages.

Avoid:

- port scanning, vulnerability probing, or brute forcing,
- authentication bypass or paywall circumvention,
- credential stuffing or leaked-credential use,
- high-volume crawling that could disrupt a service.

Record the source, query, result count, timestamp, and any filters applied.

## Normalization methodology

Normalization must be deterministic and tested. Document decisions for:

- case folding,
- trailing dots,
- `www` handling,
- default ports,
- URL fragments and query strings,
- punycode and internationalized domain names,
- apex/registrable-domain extraction,
- timestamp format (UTC, ISO 8601 preferred).

Preserve the original value so reviewers can audit transformations.

## Deduplication methodology

Use multiple strategies and keep merge provenance:

- exact normalized match,
- apex-domain grouping,
- content hash match,
- near-duplicate content similarity,
- shared redirect destination,
- reused screenshot or template.

Do not merge two candidates solely because they share hosting. Record why a
merge occurred and what was retained.

## Verification methodology

Verification answers specific questions:

- Does the domain resolve?
- Is a public page reachable?
- What is the final URL after redirects?
- Does the content match the research question?
- Is the result stable across a small number of checks?

Verification does not answer:

- Who legally owns the site?
- Is the operator guilty of a crime?
- Is the infrastructure exclusively used by one group?

Use bounded timeouts, conservative retries, and polite request rates.
Record failures as failures, not as evidence of non-existence.

## Classification methodology

Classification should combine:

- page context and purpose,
- visible gambling-related functionality or promotion,
- corroborating indicators,
- human review,
- optional advisory AI annotations.

A keyword alone is insufficient. The same word can appear in news, education,
regulation, blocking notices, unrelated commerce, or satire. Use the
illustrative vocabulary in `config/categories.yaml` as a starting point, then
define and validate a project-specific rubric.

For every label, record:

- label and confidence,
- evidence references,
- rationale,
- reviewer identity or role,
- review timestamp,
- alternative explanations considered.

## Infrastructure and indicator methodology

Indicators are useful for pivoting and prioritization. Treat them as leads.

Common indicators and caveats:

| Indicator | Useful for | Caveat |
| --- | --- | --- |
| IP address | Hosting correlation | Shared CDN/hosting is common |
| Certificate SAN/hash | Finding related domains | Wildcards and shared certs create false positives |
| Nameserver | Infrastructure grouping | Popular providers serve many unrelated sites |
| Favicon hash | Template/clone detection | Common templates are reused widely |
| Analytics/publisher ID | Affiliation hints | IDs can be copied or shared legitimately |
| Content hash | Duplicate detection | Dynamic pages change frequently |
| Redirect chain | Traffic routing | Affiliate and parking services complicate ownership |

Record the observation time. Infrastructure changes quickly, and a correlation
that was valid last week may not be valid today.

## AI-assisted analysis methodology

The Netra API is required by the competition, but official details must be
verified. Until then, treat AI integration as planned.

When implemented:

- Use a versioned prompt and record its identifier.
- Send only the minimum necessary, non-sensitive context.
- Do not send API keys, private evidence, or personal data.
- Record model name, timestamp, input references, and output.
- Treat AI output as an annotation, never as a final decision.
- Require a human reviewer to confirm or override every label.
- Test for hallucinations and unsupported claims.

AI must never automatically determine final submission validity.

## Scoring and prioritization

The local datasets contain score-like fields, but this project does not yet
define or endorse a scoring rubric. Do not invent a formula and present it as
official.

A future rubric should be:

- documented and versioned,
- reproducible from recorded inputs,
- tested against known examples,
- explicit about uncertainty,
- subordinate to human review.

Any competition-specific scoring rules must come from the official handbook.

## Quality control

Before a finding enters a dossier:

- [ ] Source and timestamp recorded.
- [ ] Original and normalized values retained.
- [ ] Evidence hashed where applicable.
- [ ] Alternative explanations considered.
- [ ] AI output, if any, marked advisory.
- [ ] Human reviewer recorded a rationale.
- [ ] Claim strength matches evidence strength.
- [ ] No secrets, personal data, or unrelated private information included.

## False positives and limitations

Expect false positives from:

- shared hosting and CDNs,
- copied templates,
- keyword ambiguity,
- parked or expired domains,
- sinkholes and law-enforcement seizures,
- geo-blocking and CAPTCHAs,
- stale datasets,
- timeouts mistaken for absence.

State these limitations in reports. A careful "inconclusive" is better than a
confident error.

## Legal and ethical boundaries

- Follow applicable law and the competition rules.
- Use only permitted, passive sources.
- Do not access private accounts or non-public data.
- Do not interact with illegal content beyond what is necessary for safe
  documentation; escalate to authorities where appropriate.
- Protect personal data and minimize retention.
- Do not publish unredacted sensitive evidence.
- Keep the audit trail honest, including mistakes and corrections.
