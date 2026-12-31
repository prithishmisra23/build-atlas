# Problem

Public APIs and resource-intensive operations need controls that limit excessive request rates without permanently blocking legitimate clients.

Build a small rate limiter that allows a configurable number of events per client key in a rolling time window. The exercise focuses on correctness under concurrent requests, not merely counting requests in a dictionary.

## Constraints
- Use Python 3.10+ and the standard library.
- Persist events in SQLite.
- Keep the example local and educational.
- Do not treat caller-supplied keys as authenticated identities.

## Success
A caller receives an allow decision while below the limit and a clear retry delay when the limit has been reached.
