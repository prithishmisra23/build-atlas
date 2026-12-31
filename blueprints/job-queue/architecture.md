# Architecture

```mermaid
flowchart LR
 Producer --> API --> Store[(Job Store)]
 Worker --> Store
 Worker --> Handler
 Worker --> DLQ[(Dead-letter Queue)]
 Worker --> Metrics
```

Use leases or visibility timeouts for worker claims. Treat processing as at-least-once. Use idempotency keys for side-effecting handlers. Consider a broker only after measuring throughput and operational needs.

## Security and operational considerations
Document trust boundaries, failure modes, and observability before deployment.
