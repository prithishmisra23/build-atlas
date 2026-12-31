# JSONL Log Analyzer

Reads newline-delimited JSON records and reports level counts, status counts, average latency, p95 latency and malformed-record count.

```bash
python -m unittest -v
```

Input is an iterable of JSON lines with optional `level`, `status` and `latency_ms` fields. This lab is intentionally a pure function: add file streaming, time-window aggregation and redaction as extensions. It does not infer incidents from log counts.
