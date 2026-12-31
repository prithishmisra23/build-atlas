# Durable Background Job Queue

A local learning implementation of a persistent job queue using Python 3.10+ and SQLite. It demonstrates idempotent enqueue, worker claims, expiring leases, exponential retry backoff and dead-letter state.

## Run the tests

    python -m unittest -v

## Use it from Python

    from job_queue import JobQueue

    jobs = JobQueue("jobs.sqlite3", max_attempts=3, lease_seconds=30)
    job_id = jobs.enqueue({"kind": "send-email"}, idempotency_key="signup-42")
    job = jobs.claim("worker-1")

    if job:
        try:
            # Perform the task. Make the side effect idempotent in real systems.
            jobs.ack(job["id"], "worker-1")
        except Exception as error:
            jobs.fail(job["id"], "worker-1", str(error))

## Semantics

- Enqueue returns the existing job ID when an idempotency key is repeated.
- Claim atomically leases the oldest available queued job to one worker.
- Expired leases become eligible for another worker.
- Failed jobs are retried with capped exponential backoff.
- Jobs reaching max_attempts move to dead state.
- Only the current owning worker can acknowledge or fail a running job.

## Limitations

This is an educational single-node queue, not a production broker. It does not provide exactly-once side effects, distributed scheduling, worker heartbeats, payload encryption, priority lanes, cancellation or an administrative dead-letter UI. A worker may perform an external side effect and crash before acknowledgement; handlers must be idempotent or use an outbox/transactional integration pattern.
