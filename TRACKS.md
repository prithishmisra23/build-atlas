# Learning Tracks

Tracks group blueprints and focused labs by engineering capability. Time estimates are planning ranges for a first implementation, not guarantees.

## Prerequisite graph

```mermaid
flowchart TD
  P[Python fundamentals] --> U[URL Shortener · 4–6h]
  P --> C[TTL + LRU Cache · 2–3h]
  P --> L[JSONL Log Analyzer · 2–3h]
  P --> F[Configuration Loader · 1–2h]
  U --> R[Rate Limiter · 4–6h]
  U --> Q[Background Job Queue · 6–8h]
  R --> B[Circuit Breaker · 2–3h]
  B --> Y[Retry Policy · 2–3h]
  H[HTTP + HMAC basics] --> W[Webhook Verifier · 2–3h]
  P --> D[Document Q&A · 4–6h]
  D --> V[Hybrid retrieval extension]
```

## Product engineering

1. URL Shortener — HTTP, validation, persistence, redirects (4–6h).
2. Configuration Loader — safe defaults, environment precedence and validation (1–2h).
3. Add authentication, ownership and rate limits to the URL shortener.
4. Build a multi-tenant SaaS slice with role-based access control.

## Backend and distributed systems

1. TTL + LRU Cache — eviction, expiry and concurrency (2–3h).
2. Sliding-Window Rate Limiter — atomic decisions and HTTP 429 (4–6h).
3. Background Job Queue — leases, retries, idempotency and crash recovery (6–8h).
4. Circuit Breaker and Retry Policy — failure isolation and bounded recovery (4–6h).
5. Add metrics, tracing and load tests; then document distributed consistency trade-offs.

## Applied AI engineering

1. Document Q&A — ingestion, chunking, lexical retrieval and citations (4–6h).
2. Run the labelled evaluation set and inspect false positives/abstentions.
3. Add hybrid retrieval and reranking; compare Recall@k and MRR.
4. Add tenant-aware access controls and prompt-injection regression tests.

## Platform and reliability

1. Configuration Loader — validated startup configuration.
2. Webhook Verifier — HMAC, timestamp tolerance and replay-risk boundaries.
3. Retry Policy — exponential backoff, bounded attempts and idempotency.
4. Circuit Breaker — closed/open/half-open state transitions.
5. JSONL Log Analyzer — structured parsing and latency summaries.

## How to use a track

- Start with prerequisites, not star counts.
- Draw the architecture before coding.
- Keep a short engineering log of decisions and failures.
- Finish the verification tasks before adding extensions.
- Use the [self-assessment rubric](docs/SELF_ASSESSMENT.md) after completing a project.
- Publish your own implementation with attribution to references.
