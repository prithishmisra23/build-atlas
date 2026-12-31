# URL Shortener — Reference Implementation

A deliberately small, runnable reference implementation for the Build Atlas URL Shortener blueprint. It uses Python 3.10+ and SQLite; no third-party dependencies are required.

## Run

```bash
python app.py
```

Create a link:

```bash
curl -X POST http://127.0.0.1:8000/api/links \
  -H 'Content-Type: application/json' \
  -d '{"url":"https://example.com"}'
```

Open the returned short URL to follow the redirect. Inspect basic statistics at `/api/links/<code>`.

## Test

```bash
python -m unittest -v
```

## Design notes

- SQLite provides durable mappings and a primary-key uniqueness constraint.
- Short codes are generated with Python's cryptographic random generator.
- Only absolute HTTP and HTTPS destinations are accepted.
- The server does not fetch destination URLs, avoiding the common URL-preview SSRF pitfall.
- The demo intentionally has no authentication, rate limiting, expiry, abuse detection, or production deployment configuration.

**Not production-ready.** Before public deployment, add rate limiting, abuse reporting, operational monitoring, retention policy, reverse-proxy configuration, and a security review. Do not expose the demo directly to the public internet as-is.
