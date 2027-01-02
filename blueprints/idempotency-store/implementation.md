# Implementation plan

## Milestone 1 — Define the request identity

Choose a caller-scoped idempotency key and compute a stable fingerprint from canonical request data. Never let a client reuse one key for different payloads.

## Milestone 2 — Implement atomic claims

Use a database transaction to create or inspect a key. Distinguish new, in-progress, completed and mismatched requests.

## Milestone 3 — Persist and replay

Run the callback outside the claim transaction, then persist a JSON-serializable response using an ownership token. Release the claim after callback failure.

## Milestone 4 — Verify failure boundaries

Test concurrent requests, stale leases, retries and payload mismatch. Document the crash window between external side effects and response persistence.
