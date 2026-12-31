# Runnable examples

Build Atlas maintains ten Python reference implementations. Each directory includes a local README, tests and a threat-model note.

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

## Run all example tests

From the repository root:

```bash
for d in examples/*; do
  if [ -f "$d/test_app.py" ] || [ -f "$d/test_queue.py" ]; then
    echo "== $d =="
    (cd "$d" && python -m unittest -v)
  fi
done
```

All examples are educational reference implementations. Read the local threat model before adapting any example for a networked or production environment.
