# Reproducible microbenchmarks

Benchmarks are diagnostic tools, not universal performance claims. Run them on an otherwise idle machine and retain the emitted JSON with the machine, runtime and command context when comparing revisions.

## Run

Requires Python 3.10+ and no third-party packages.

```bash
python benchmarks/bench_rate_limiter.py --operations 100000 --keys 1000
python benchmarks/bench_job_queue.py --operations 10000
```

Each script reports elapsed time, throughput and latency percentiles (p50, p95, p99). Queue measurements include SQLite writes and claims; rate-limiter measurements include the in-process Python implementation. These workloads are intentionally simple and are not comparable to distributed services or other hardware.

## Interpretation

- Compare runs on the same machine, Python version, database settings and workload.
- Use multiple runs; report median throughput rather than the best run.
- Percentiles are per-operation wall-clock samples and include interpreter/scheduler noise.
- Do not use these numbers as production capacity estimates.
