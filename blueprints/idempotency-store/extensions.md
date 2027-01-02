# Extension challenges

## Beginner

Add an HTTP middleware adapter that extracts the Idempotency-Key header and scopes keys by authenticated account.

## Intermediate

Add response retention and safe cleanup, lease renewal, metrics for replay/conflict/in-progress outcomes, and tests for cleanup races.

## Advanced

Compare SQLite with PostgreSQL row locking. Design an outbox-backed workflow for coordinating a database write and message publication. State the consistency guarantees and crash-recovery protocol.
