# Architecture

```mermaid
flowchart LR
 Producer --> Enqueue[Enqueue API]
 Enqueue --> Store[(Durable job store)]
 Worker --> Claim[Atomic claim + lease]
 Claim --> Store
 Worker --> Handler[Task handler]
 Handler --> Ack[Acknowledge]
 Handler --> Retry[Retry with backoff]
 Retry --> Store
 Retry --> DLQ[Dead-letter state]
```

Use leases or visibility timeouts for worker claims. Treat processing as at-least-once. Use idempotency keys for side-effecting handlers. Consider a broker only after measuring throughput and operational needs.

## Security and operational considerations

Document trust boundaries, failure modes, and observability before deployment.
