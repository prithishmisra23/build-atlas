"""Microbenchmark for SQLite queue enqueue + claim operations."""
import argparse
import json
import platform
import statistics
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples" / "job-queue"))
from job_queue import JobQueue


def percentile(values, fraction):
    ordered = sorted(values)
    return ordered[min(len(ordered) - 1, int((len(ordered) - 1) * fraction))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--operations", type=int, default=10_000)
    args = parser.parse_args()
    if args.operations <= 0:
        parser.error("operations must be positive")

    with tempfile.TemporaryDirectory() as directory:
        queue = JobQueue(str(Path(directory) / "benchmark.sqlite3"), max_attempts=1)
        samples = []
        started = time.perf_counter()
        for index in range(args.operations):
            before = time.perf_counter_ns()
            queue.enqueue({"sequence": index}, now=100)
            queue.claim("benchmark-worker", now=100)
            samples.append((time.perf_counter_ns() - before) / 1_000_000)
        elapsed = time.perf_counter() - started

    print(json.dumps({
        "benchmark": "sqlite-job-queue-enqueue-claim",
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "operations": args.operations,
        "pairs_per_second": round(args.operations / elapsed, 2),
        "elapsed_seconds": round(elapsed, 6),
        "latency_ms": {"p50": round(percentile(samples, .50), 6),
                       "p95": round(percentile(samples, .95), 6),
                       "p99": round(percentile(samples, .99), 6)},
    }, indent=2))


if __name__ == "__main__":
    main()
