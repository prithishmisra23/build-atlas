"""Cross-connection integration tests for queue ownership and concurrent claims."""
import tempfile
import threading
import unittest
from pathlib import Path
from job_queue import JobQueue


class QueueIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = str(Path(self.temp.name) / "integration.db")
        self.queue = JobQueue(self.database, max_attempts=3, lease_seconds=30)

    def tearDown(self):
        self.temp.cleanup()

    def test_concurrent_workers_claim_each_job_at_most_once(self):
        job_ids = {self.queue.enqueue({"sequence": i}, now=100) for i in range(24)}
        barrier = threading.Barrier(8)
        claimed = []
        lock = threading.Lock()

        def worker(index):
            client = JobQueue(self.database, max_attempts=3, lease_seconds=30)
            barrier.wait()
            local = []
            while True:
                job = client.claim(f"worker-{index}", now=100)
                if job is None:
                    break
                local.append(job["id"])
            with lock:
                claimed.extend(local)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=10)
            self.assertFalse(thread.is_alive(), "worker did not finish")

        self.assertEqual(set(claimed), job_ids)
        self.assertEqual(len(claimed), len(set(claimed)))
        self.assertEqual(len(claimed), 24)

    def test_expired_owner_cannot_ack_reclaimed_job(self):
        job_id = self.queue.enqueue({"operation": "reconcile"}, now=100)
        first = self.queue.claim("worker-old", now=100)
        second = self.queue.claim("worker-new", now=131)
        self.assertEqual(first["id"], job_id)
        self.assertEqual(second["id"], job_id)
        self.assertFalse(self.queue.ack(job_id, "worker-old", now=132))
        self.assertTrue(self.queue.ack(job_id, "worker-new", now=132))

    def test_idempotent_enqueue_survives_new_client_instance(self):
        job_id = self.queue.enqueue({"kind": "invoice"}, "invoice-900", now=100)
        other_client = JobQueue(self.database)
        self.assertEqual(other_client.enqueue({"kind": "different"}, "invoice-900", now=101), job_id)


if __name__ == "__main__":
    unittest.main()
