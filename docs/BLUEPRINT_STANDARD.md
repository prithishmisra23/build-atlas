# Build Blueprint Standard

A Build Atlas blueprint is a small, reviewable contract between an author and a learner. It describes the intended outcome and how to verify it without pretending that prose alone proves correctness.

## Required files

- `blueprint.yaml`: catalogue metadata.
- `problem.md`: user, context, constraints, success metric.
- `product-spec.md`: user stories, requirements, acceptance criteria.
- `architecture.md`: components, data flow, data model, decisions, security.
- `implementation.md`: ordered milestones with expected outcomes.
- `verification.md`: automated and manual checks, environment, known gaps.
- `failure-lab.md`: safe failure, observation, diagnosis, recovery.
- `extensions.md`: progressively harder changes with user value.
- `ship-checklist.md`: security, operations, deployment readiness.

## Status meanings

- `specification`: learning plan exists; no runnable reference implementation is claimed.
- `reference-implementation`: code exists, but the full verification bar has not yet been met.
- `verified`: the declared checks pass in the documented environment and the verification evidence is available.

## Verification is layered

1. Structural validation checks required metadata and files.
2. Project tests check implementation behaviour.
3. Reproducibility checks run setup and tests in a clean environment.
4. Human review checks pedagogy, trade-offs, safety, and honesty.

A structural pass must never be presented as proof of software correctness.
