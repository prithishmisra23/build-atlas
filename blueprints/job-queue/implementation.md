# Implementation plan

1. Persist jobs and implement a worker that claims queued jobs.
2. Add lease expiry so abandoned jobs become claimable again.
3. Add bounded exponential backoff with jitter and dead-letter state.
4. Add idempotency keys, graceful shutdown, metrics, and operator inspection.
