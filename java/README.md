# Java reference implementations

Build Atlas now includes dependency-free Java 21 implementations for three core distributed-systems patterns.

## Projects

| Project | Implementation | Key properties |
|---|---|---|
| Rate limiter | `java/rate-limiter` | Per-key sliding window, monotonic time, bounded key state |
| Retry policy | `java/retry-policy` | Exponential backoff, cap, jitter injection, retry classification |
| Circuit breaker | `java/circuit-breaker` | Closed/open/half-open states, recovery timeout, single probe |

## Requirements

- JDK 21+
- No third-party dependencies
- POSIX shell for the commands below (or run the equivalent `javac` / `java` commands on Windows)

## Run all checks

```sh
java/scripts/test-all.sh
```

Each project is independently compilable. The tests are executable Java programs and fail with a non-zero exit code when an assertion fails.

## Design notes

- Elapsed-time decisions use `System.nanoTime()` rather than wall-clock time.
- State transitions are synchronized at the component boundary.
- Random jitter is injected so retry tests remain deterministic.
- These are educational single-process references. They are not distributed coordination systems; multi-instance deployments need shared atomic state or a dedicated coordination service.
