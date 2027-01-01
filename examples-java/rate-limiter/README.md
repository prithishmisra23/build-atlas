# Java sliding-window rate limiter

Dependency-free Java 17+ reference implementation. It uses a per-key deque of monotonic timestamps and synchronizes state transitions so concurrent callers cannot exceed the configured limit.

## Run

```sh
javac -d out src/main/java/RateLimiter.java src/test/java/RateLimiterTest.java
java -cp out RateLimiterTest
```

## Guarantees and limits

- A request is admitted only when fewer than `limit` timestamps remain in the rolling window.
- Events at or before the cutoff are expired.
- Keys have independent budgets; the implementation is process-local and in-memory.
- Synchronization gives correctness, not high-throughput scalability. A production distributed limiter needs shared atomic storage, bounded key cardinality, eviction, and operational metrics.
