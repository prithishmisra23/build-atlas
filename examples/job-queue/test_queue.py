import tempfile, unittest
from pathlib import Path
from job_queue import JobQueue

class JobQueueTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.queue = JobQueue(str(Path(self.temp.name) / "jobs.db"), max_attempts=2, lease_seconds=5)
    def tearDown(self): self.temp.cleanup()

    def test_enqueue_claim_and_ack(self):
        job_id = self.queue.enqueue({"task":"email"}, now=100)
        job = self.queue.claim("worker-a", now=100)
        self.assertEqual(job["id"], job_id)
        self.assertEqual(job["attempt"], 1)
        self.assertTrue(self.queue.ack(job_id, "worker-a", now=101))
        self.assertEqual(self.queue.get(job_id)["status"], "succeeded")

    def test_idempotency_key_returns_original_job(self):
        first = self.queue.enqueue({"n":1}, "request-123", now=100)
        second = self.queue.enqueue({"n":2}, "request-123", now=101)
        self.assertEqual(first, second)

    def test_retry_backoff_then_dead_letter(self):
        job_id = self.queue.enqueue({"task":"unstable"}, now=100)
        self.queue.claim("worker-a", now=100)
        self.assertEqual(self.queue.fail(job_id, "worker-a", "temporary", now=100), "queued")
        self.assertIsNone(self.queue.claim("worker-b", now=100))
        self.assertEqual(self.queue.claim("worker-b", now=101)["attempt"], 2)
        self.assertEqual(self.queue.fail(job_id, "worker-b", "still broken", now=101), "dead")
        self.assertEqual(self.queue.get(job_id)["status"], "dead")

    def test_expired_lease_is_reclaimed(self):
        job_id = self.queue.enqueue({"task":"crash-safe"}, now=100)
        self.queue.claim("worker-a", now=100)
        reclaimed = self.queue.claim("worker-b", now=106)
        self.assertEqual(reclaimed["id"], job_id)
        self.assertEqual(reclaimed["attempt"], 2)

    def test_worker_cannot_ack_another_workers_job(self):
        job_id = self.queue.enqueue({"task":"guard"}, now=100)
        self.queue.claim("worker-a", now=100)
        self.assertFalse(self.queue.ack(job_id, "worker-b", now=101))
        self.assertTrue(self.queue.ack(job_id, "worker-a", now=101))

    def test_expired_final_lease_moves_to_dead(self):
        queue = JobQueue(str(Path(self.temp.name) / "final.db"), max_attempts=1, lease_seconds=2)
        job_id = queue.enqueue({"task":"crash"}, now=10)
        queue.claim("worker-a", now=10)
        self.assertIsNone(queue.claim("worker-b", now=13))
        self.assertEqual(queue.get(job_id)["status"], "dead")

    def test_stale_worker_cannot_ack_after_lease_expiry(self):
        job_id = self.queue.enqueue({"task":"expired"}, now=100)
        self.queue.claim("worker-a", now=100)
        self.assertFalse(self.queue.ack(job_id, "worker-a", now=106))

    def test_invalid_payload_rejected(self):
        with self.assertRaises(ValueError): self.queue.enqueue(["not-object"], now=100)

    def test_bad_configuration_rejected(self):
        with self.assertRaises(ValueError): JobQueue(":memory:", max_attempts=0)

if __name__ == "__main__": unittest.main()
