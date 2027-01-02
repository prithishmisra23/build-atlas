# Verification

Run from examples/idempotency-store/:

    python -m unittest -v

## Required checks

- Same key and fingerprint replays the stored response.
- Same key with a different fingerprint is rejected.
- A second worker cannot claim an active processing lease.
- An expired lease can be reclaimed.
- A failed callback releases the key for another attempt.
- Non-JSON results fail visibly.

## Verification boundary

Passing tests verifies this local SQLite teaching implementation. It does not prove exactly-once execution across external services, multi-host coordination or production durability under every failure mode.
