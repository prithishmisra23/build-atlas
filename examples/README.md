# Runnable examples

Build Atlas maintains eleven Python reference implementations and three Java reference ports. Each implementation includes local run instructions and executable checks.

## Python references

| Example | Core concept | Run tests |
|---|---|---|
| [URL Shortener](url-shortener/) | HTTP, SQLite, redirects and validation | `cd url-shortener && python -m unittest -v` |
| [Rate Limiter](rate-limiter/) | Sliding windows and atomic decisions | `cd rate-limiter && python -m unittest -v` |
| [Job Queue](job-queue/) | Durable jobs, leases, retries and idempotency | `cd job-queue && python -m unittest -v` |
| [Document Q&A](document-qa/) | Chunking, lexical retrieval, citations and abstention | `cd document-qa && python -m unittest -v` |
| [TTL + LRU Cache](ttl-cache/) | Expiration, eviction and thread safety | `cd ttl-cache && python -m unittest -v` |
| [Circuit Breaker](circuit-breaker/) | Failure threshold and recovery state machine | `cd circuit-breaker && python -m unittest -v` |
| [Webhook Verifier](webhook-verifier/) | HMAC signature and timestamp validation | `cd webhook-verifier && python -m unittest -v` |
| [JSONL Log Analyzer](log-analyzer/) | Structured log aggregation | `cd log-analyzer && python -m unittest -v` |
| [Retry Policy](retry-policy/) | Bounded exponential backoff | `cd retry-policy && python -m unittest -v` |
| [Configuration Loader](config-loader/) | Precedence and startup validation | `cd config-loader && python -m unittest -v` |
| [Idempotency Key Store](idempotency-store/) | Duplicate request prevention, leases and response replay | `cd idempotency-store && python -m unittest -v` |

## Java reference ports

These are dependency-free Java 17+ implementations with deterministic executable tests.

| Example | Core concept | Run |
|---|---|---|
| [Sliding-window rate limiter](../examples-java/rate-limiter/) | Per-key rolling window and synchronized admission | `cd examples-java/rate-limiter && javac -d out src/main/java/RateLimiter.java src/test/java/RateLimiterTest.java && java -cp out RateLimiterTest` |
| [TTL + LRU cache](../examples-java/ttl-cache/) | Expiration and access-order eviction | `cd examples-java/ttl-cache && javac -d out src/main/java/TtlLruCache.java src/test/java/TtlLruCacheTest.java && java -cp out TtlLruCacheTest` |
| [Circuit breaker](../examples-java/circuit-breaker/) | CLOSED/OPEN/HALF_OPEN recovery state machine | `cd examples-java/circuit-breaker && javac -d out src/main/java/CircuitBreaker.java src/test/java/CircuitBreakerTest.java && java -cp out CircuitBreakerTest` |

## Integration coverage

The URL shortener integration suite exercises the HTTP API, SQLite persistence, statistics and redirects end-to-end. The job queue integration suite checks concurrent worker claims, lease ownership and idempotency across independent client instances. Both suites are included in CI.

## Run all Python example tests

From the repository root:

```sh
for d in examples/*; do
  if [ -f "$d/test_app.py" ] || [ -f "$d/test_queue.py" ]; then
    echo "== $d =="
    (cd "$d" && python -m unittest -v)
  fi
done
```

All examples are educational reference implementations. Read the local threat model and limitations before adapting any example for a networked or production environment.
