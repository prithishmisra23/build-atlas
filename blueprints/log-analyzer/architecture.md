# Architecture

```mermaid
flowchart TD
  Input[Caller input] --> Validate[Validate input]
  Validate --> Core[Build a structured log analyzer logic]
  Core --> State[Bounded internal state]
  Core --> Result[Result or documented error]
  Tests[Deterministic tests] --> Core
```

## Components
- Interface validates inputs and exposes the operation.
- Core owns the algorithm and state transitions.
- Tests exercise expected behaviour, boundaries and failure paths.

## Trade-offs
Logs may contain secrets and personal data. Redaction and bounded streaming are required before production use.
