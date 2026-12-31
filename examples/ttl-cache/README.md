# TTL + LRU Cache

A thread-safe in-memory cache combining time-to-live expiration and least-recently-used eviction.

```bash
python -m unittest -v
```

The cache uses an injectable monotonic clock for deterministic expiry tests. It is process-local and loses contents on restart. It is not a distributed cache and has no persistence or cross-process invalidation.
