"""Summarise newline-delimited JSON application logs."""
import json
from collections import Counter

def analyze(lines):
    levels, statuses, latencies = Counter(), Counter(), []
    malformed = 0
    for raw in lines:
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
            if not isinstance(record, dict):
                raise ValueError("record must be an object")
            level = str(record.get("level", "UNKNOWN")).upper()
            levels[level] += 1
            if "status" in record:
                statuses[str(record["status"])] += 1
            if "latency_ms" in record:
                value = float(record["latency_ms"])
                if value < 0:
                    raise ValueError("latency must be non-negative")
                latencies.append(value)
        except (json.JSONDecodeError, ValueError, TypeError):
            malformed += 1
    ordered = sorted(latencies)
    p95 = ordered[max(0, int(0.95 * len(ordered) + 0.999999) - 1)] if ordered else None
    return {"total": sum(levels.values()), "levels": dict(sorted(levels.items())),
            "statuses": dict(sorted(statuses.items())), "latency_count": len(latencies),
            "latency_avg_ms": sum(latencies) / len(latencies) if latencies else None,
            "latency_p95_ms": p95, "malformed": malformed}
