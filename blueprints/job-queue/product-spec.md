# Product specification

## User stories
- A client submits a job and receives an identifier.
- A worker claims and processes available jobs.
- Failed jobs retry under a bounded policy.
- An operator inspects failed jobs.

## Requirements
Use states queued, running, succeeded, retrying, and dead-lettered. Track attempts, availability time, lease expiry, and idempotency key. Assume at-least-once delivery; do not promise exactly-once execution.
