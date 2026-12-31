# Extensions

## Level 1
Add per-route limits and configurable policies.

## Level 2
Add HTTP headers for quota limit, remaining capacity and reset time.

## Level 3
Implement a token-bucket strategy and compare burst behaviour with the sliding-window log.

## Level 4
Replace SQLite with Redis and make the check-and-update operation atomic. Add integration tests for concurrent clients and document what happens during datastore failure.
