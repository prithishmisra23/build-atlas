# Architecture

```mermaid
flowchart TD
  Input[Caller input] --> Validate[Validate input]
  Validate --> Core[Core Build a circuit breaker logic]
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
A breaker does not replace timeouts, bulkheads, metrics or per-destination isolation.
