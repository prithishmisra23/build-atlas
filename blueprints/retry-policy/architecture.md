# Architecture

```mermaid
flowchart TD
  Input[Caller input] --> Validate[Validate input]
  Validate --> Core[Build a bounded retry policy logic]
  Core --> State[Bounded internal state]
  Core --> Result[Result or documented error]
  Tests[Deterministic tests] --> Core
```

## Components
- Interface validates inputs and exposes the operation.
- Core owns the algorithm and state transitions.
- Tests exercise expected behaviour, boundaries and failure paths.

## Trade-offs
Only retry idempotent operations or operations protected by idempotency keys. Bound total deadlines.
