# Architecture

```mermaid
flowchart TD
  Input[Caller input] --> Validate[Validate input]
  Validate --> Core[Build a validated configuration loader logic]
  Core --> State[Bounded internal state]
  Core --> Result[Result or documented error]
  Tests[Deterministic tests] --> Core
```

## Components
- Interface validates inputs and exposes the operation.
- Core owns the algorithm and state transitions.
- Tests exercise expected behaviour, boundaries and failure paths.

## Trade-offs
Do not store secrets in ordinary config files or print complete config objects to logs.
