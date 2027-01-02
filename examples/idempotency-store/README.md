# Idempotency Key Store

A small SQLite-backed reference for preventing duplicate side effects when clients retry API requests. Useful for payment, checkout, order-creation and webhook handlers.

## Run

    python -m unittest -v

## Example

    from store import IdempotencyStore

    store = IdempotencyStore("service.sqlite3")
    response = store.execute(
        key="client-generated-key",
        request_hash="sha256-of-canonical-request",
        operation=lambda: {"status": "created", "order_id": "ord_123"},
    )

The first request claims the key and runs the operation. A completed replay returns the stored JSON response. Reusing a key with a different request hash raises IdempotencyConflict. A concurrent request raises RequestInProgress. Expired processing leases can be reclaimed.

## Contract and limitations

- SQLite transactions serialize key claims; each operation uses a short transaction.
- The business operation runs outside the database transaction. This avoids holding a write lock during network work but cannot provide exactly-once effects across an external service and SQLite.
- A process crash after the external side effect but before response persistence can cause a retry to repeat that side effect after lease expiry. Use downstream idempotency, an outbox, or a transactional resource boundary for stronger guarantees.
- Responses must be JSON-serializable. Hash canonical request content at the API boundary; do not trust a client-supplied hash without validation.
- Use a sufficiently long lease and add heartbeats for long-running work. This teaching implementation has no lease renewal or retention cleanup.
- SQLite is suitable for a local/single-host reference, not a multi-region distributed coordination service.
