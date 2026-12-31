# Webhook Signature Verification

Verifies timestamped webhook payloads with HMAC-SHA256 and constant-time signature comparison.

```bash
python -m unittest -v
```

The signature covers the exact raw request bytes and timestamp. In a real HTTP handler, verify before parsing JSON, enforce body-size limits, keep the secret outside source control, and add durable event-ID deduplication. Timestamp checks reduce replay risk but do not provide exactly-once processing.
