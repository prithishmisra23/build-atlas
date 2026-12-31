# Architecture

```mermaid
flowchart LR
 Client --> Handler[HTTP Handler]
 Handler --> Validate[Validate request]
 Validate --> Limiter[Sliding-window limiter]
 Limiter --> Tx[Atomic write transaction]
 Tx --> DB[(SQLite event log)]
 Limiter --> Decision{Within quota?}
 Decision -->|Yes| Allow[Allow request]
 Decision -->|No| Reject[HTTP 429 + retry_after]
```

The HTTP handler validates the request envelope and delegates the decision to SlidingWindowLimiter. The limiter owns the SQLite schema and performs the count-and-insert operation inside a write transaction.

## Data model

rate_events(id, client_key, occurred_at)

An index on (client_key, occurred_at) supports the rolling-window lookup. The decision uses BEGIN IMMEDIATE so competing writers serialize before counting and inserting.

## Trade-offs

A sliding-window log is easy to reason about but stores one row per accepted event. SQLite is useful for a single-node exercise, not a distributed gateway. A production design may use Redis scripts or another atomic shared store, but must explicitly choose its consistency and failure behaviour.
