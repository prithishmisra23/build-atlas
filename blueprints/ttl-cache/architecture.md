# Architecture

```mermaid
flowchart TD
  Input[Caller input] --> Validate[Validate input]
  Validate --> Core[Core Build a TTL and LRU cache logic]
  Core --> State[Bounded internal state]
  Core --> Result[Result or documented error]
  Tests[Deterministic tests] --> Core
```

## Components
- Interface: validates inputs and exposes the operation.
- Core: owns the algorithm and state transitions.
- Tests: exercise expected behaviour, boundary conditions and failure paths.

## Key decisions
Prefer a small explicit API, inject time or side effects where deterministic tests need control, and keep state ownership inside the component.

## Trade-offs
A cache is process-local and not durable. It must not be used as an authorization or source-of-truth store.
