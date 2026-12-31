# Sliding-Window Rate Limiter

A runnable rate limiter using Python 3.10+ and SQLite. It demonstrates per-key request limits over a rolling time window, atomic updates and HTTP 429 responses.

## Run

    python app.py --limit 5 --window 60

In another terminal:

    curl -i -X POST http://127.0.0.1:8001/check -H "Content-Type: application/json" -d '{"key":"demo-client"}'

Run tests:

    python -m unittest -v

## Algorithm

For a request at time t, count events for the key in the interval (t - window, t]. If the count is below the configured limit, record the event and allow the request. Otherwise return HTTP 429 and a retry delay.

SQLite BEGIN IMMEDIATE serialises the read-check-write transaction so concurrent writers cannot all pass based on the same stale count.

## Important limitations

This is a learning implementation, not an internet-facing production gateway. It uses a single SQLite database, has no distributed coordination, trusts the supplied client key, and does not authenticate callers. Production requires trusted identity, bounded retention, metrics, operational controls and a deliberate multi-instance consistency model.
