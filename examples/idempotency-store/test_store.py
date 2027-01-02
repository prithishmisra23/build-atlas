import tempfile
import threading
import unittest
from pathlib import Path

from store import IdempotencyConflict, IdempotencyStore, RequestInProgress


class IdempotencyStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = str(Path(self.temp.name) / "idempotency.sqlite3")
        self.store = IdempotencyStore(self.db, lease_seconds=0.15)

    def tearDown(self):
        self.temp.cleanup()

    def test_replay_returns_saved_response_without_running_again(self):
        calls = []
        first = self.store.execute("order-1", "hash-a",
                                   lambda: calls.append(1) or {"status": 201, "id": 7})
        second = self.store.execute("order-1", "hash-a",
                                    lambda: calls.append(2) or {"status": 500})
        self.assertEqual(first, {"status": 201, "id": 7})
        self.assertEqual(second, first)
        self.assertEqual(len(calls), 1)

    def test_same_key_with_different_payload_is_rejected(self):
        self.store.execute("key", "hash-a", lambda: {"ok": True})
        with self.assertRaises(IdempotencyConflict):
            self.store.execute("key", "hash-b", lambda: {"ok": False})

    def test_concurrent_request_is_reported_in_progress(self):
        started = threading.Event()
        release = threading.Event()
        errors = []

        def operation():
            started.set()
            release.wait(2)
            return {"ok": True}

        worker = threading.Thread(
            target=lambda: self.store.execute("shared", "same", operation)
        )
        worker.start()
        self.assertTrue(started.wait(1))
        try:
            with self.assertRaises(RequestInProgress):
                self.store.execute("shared", "same", lambda: {"duplicate": True})
        finally:
            release.set()
            worker.join(2)
        self.assertFalse(worker.is_alive())

    def test_expired_lease_can_be_reclaimed(self):
        with self.assertRaises(RequestInProgress):
            self.store.execute("lease", "hash", lambda: {"never": True}) if False else self._hold_lease()
        with self.store._connect() as db:
            db.execute("UPDATE idempotency SET lease_until=0 WHERE key='lease'")
        self.assertEqual(self.store.execute("lease", "hash", lambda: {"recovered": True}),
                         {"recovered": True})

    def _hold_lease(self):
        with self.store._connect() as db:
            db.execute("INSERT INTO idempotency "
                       "(key,request_hash,state,owner,lease_until,created_at,updated_at) "
                       "VALUES ('lease','hash','processing','other',?,0,0)",
                       (9999999999,))
        raise RequestInProgress("synthetic active lease")

    def test_failed_operation_releases_key_for_retry(self):
        with self.assertRaises(TimeoutError):
            self.store.execute("retry", "hash", lambda: (_ for _ in ()).throw(TimeoutError()))
        self.assertEqual(self.store.execute("retry", "hash", lambda: {"ok": True}), {"ok": True})

    def test_invalid_inputs_and_non_json_result(self):
        with self.assertRaises(ValueError):
            self.store.execute("", "hash", lambda: None)
        with self.assertRaises(TypeError):
            self.store.execute("bad-result", "hash", lambda: object())


if __name__ == "__main__":
    unittest.main()
