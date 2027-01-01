# Java circuit breaker

Dependency-free Java 17+ circuit breaker with CLOSED, OPEN and HALF_OPEN states. The half-open state admits one probe at a time.

## Run

```sh
javac -d out src/main/java/CircuitBreaker.java src/test/java/CircuitBreakerTest.java
java -cp out CircuitBreakerTest
```

Call `recordSuccess` or `recordFailure` exactly once for each admitted operation. In production, wrap calls in a helper that guarantees one outcome even when exceptions occur. This reference is process-local and intentionally omits metrics, slow-call thresholds and distributed coordination.
