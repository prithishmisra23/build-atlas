# Retry Policy

A bounded retry helper with exponential backoff and injectable sleep/jitter functions.

```bash
python -m unittest -v
```

The caller supplies the retry predicate. Retry only transient, idempotent operations; cap attempts and delays; and add request deadlines. This helper does not classify HTTP status codes or implement Retry-After parsing.
