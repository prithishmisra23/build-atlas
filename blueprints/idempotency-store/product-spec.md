# Product specification

## User stories

- As an API caller, I can retry after an ambiguous timeout without duplicating a completed operation.
- As a service, I can reject a key reused for a different request.
- As a concurrent worker, I can detect that another worker currently owns a key.
- As an operator, I can recover a processing key after its lease expires.

## Functional requirements

- Persist keys and request fingerprints.
- Claim a key atomically.
- Store and replay JSON responses.
- Reject payload mismatch.
- Represent in-progress requests and reclaim expired leases.

## Acceptance criteria

- A completed replay does not execute the callback again.
- Concurrent claims do not both execute the callback.
- Callback failure releases the claim for retry.
- Limitations around external side effects are documented.
