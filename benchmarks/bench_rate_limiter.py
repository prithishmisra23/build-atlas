"""Microbenchmark for the Python rate limiter reference."""
import argparse
import json
import platform
import sys
import time
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples" / "rate-limiter"))
from app import SlidingWindowLimiter


def percentile(values, fraction):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int((len(ordered) - 1) * fraction))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--operations", type=int, default=100_000)
    parser.add_argument("--keys", type=int, default=1_000)
    args = parser.parse_args()
    if args.operations <= 0 or args.keys <= 0:
        parser.error("operations and keys must be positive")

    with tempfile.TemporaryDirectory() as directory:
        limiter = SlidingWindowLimiter(str(Path(directory) / "rate.db"), limit=1000, window_seconds=60)
        samples = []
        started = time.perf_counter()
        for index in range(args.operations):
            key = f"key-{index % args.keys}"
            before = time.perf_counter_ns()
            limiter.check(key, now=100.0)
            samples.append((time.perf_counter_ns() - before) / 1_000_000)
        elapsed = time.perf_counter() - started
    print(json.dumps({
        "benchmark": "python-sliding-window-rate-limiter",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "operations": args.operations,
        "keys": args.keys,
        "elapsed_seconds": round(elapsed, 6),
        "throughput_ops_per_second": round(args.operations / elapsed, 2),
        "latency_ms": {"p50": round(percentile(samples, .50), 6),
                       "p95": round(percentile(samples, .95), 6),
                       "p99": round(percentile(samples, .99), 6)},
    }, indent=2))


if __name__ == "__main__":
    main()
