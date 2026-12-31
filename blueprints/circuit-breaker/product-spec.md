# Product specification

## User stories
- A developer can use the core capability through a small, clear interface.
- A developer can configure its important limits and behaviour.
- A developer can verify normal, boundary and failure cases.

## Functional requirements
Closed/open/half-open state machine; failure threshold; cooldown; single recovery probe; deterministic tests.

## Non-functional requirements
Deterministic behaviour, bounded resource use, explicit failure semantics and testability.

## Acceptance criteria
- The main success path works as documented.
- Invalid inputs fail safely and predictably.
- Boundary conditions have automated tests.
- Known limitations are visible to adopters.
