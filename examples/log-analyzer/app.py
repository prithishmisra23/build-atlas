"""Summarise newline-delimited JSON application logs."""
import json
import math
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
            status = str(record["status"]) if "status" in record else None
            latency = None
            if "latency_ms" in record:
                latency = float(record["latency_ms"])
                if not math.isfinite(latency) or latency < 0:
                    raise ValueError("latency must be finite and non-negative")
            # Commit counters only after the entire record has validated.
            levels[level] += 1
            if status is not None:
                statuses[status] += 1
            if latency is not None:
                latencies.append(latency)
        except (json.JSONDecodeError, ValueError, TypeError, OverflowError):
            malformed += 1
    ordered = sorted(latencies)
    p95 = ordered[max(0, math.ceil(0.95 * len(ordered)) - 1)] if ordered else None
    return {"total": sum(levels.values()), "levels": dict(sorted(levels.items())),
            "statuses": dict(sorted(statuses.items())), "latency_count": len(latencies),
            "latency_avg_ms": sum(latencies) / len(latencies) if latencies else None,
            "latency_p95_ms": p95, "malformed": malformed}
