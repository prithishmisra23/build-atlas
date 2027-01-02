# Failure lab

Use a disposable local database and synthetic callbacks only.

## Exercise 1 — Lose the response

Run a callback that records an invocation, then call execute again with the same key and fingerprint.

**Observe:** The saved response should be replayed and the callback count should remain one.

## Exercise 2 — Reuse a key incorrectly

Complete a request, then submit the same key with a different request fingerprint.

**Observe:** The store must reject the request rather than return a response for different input.

## Exercise 3 — Expire a worker lease

Set a processing row's lease timestamp into the past, then retry the request.

**Observe:** A new owner can reclaim the key. Discuss why a lease that is too short can permit overlapping work.

## Exercise 4 — Crash after the side effect

Simulate a callback that performs an external side effect and then terminates before response persistence.

**Observe:** The lease can eventually expire and a retry can repeat the side effect. Explain why an outbox or downstream idempotency is required for stronger guarantees.
