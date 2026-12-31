# Product specification

## User stories
- A developer can use the core capability through a small interface.
- A developer can configure important limits and behaviour.
- A developer can verify normal, boundary and failure cases.

## Functional requirements
JSONL parsing; level/status counts; latency average and percentile; malformed-record accounting.

## Non-functional requirements
Deterministic behaviour, bounded resource use, explicit failure semantics and testability.

## Acceptance criteria
- The main success path works as documented.
- Invalid inputs fail safely and predictably.
- Boundary conditions have automated tests.
- Known limitations are visible to adopters.
