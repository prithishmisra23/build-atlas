import tempfile, unittest
from pathlib import Path
from app import SlidingWindowLimiter

class SlidingWindowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.limiter = SlidingWindowLimiter(str(Path(self.temp.name) / "events.db"), limit=2, window_seconds=10)
    def tearDown(self): self.temp.cleanup()
    def test_allows_limit_then_blocks(self):
        self.assertTrue(self.limiter.check("alice", now=100)["allowed"])
        self.assertTrue(self.limiter.check("alice", now=101)["allowed"])
        blocked = self.limiter.check("alice", now=102)
        self.assertFalse(blocked["allowed"])
        self.assertEqual(blocked["remaining"], 0)
        self.assertEqual(blocked["retry_after"], 8)
    def test_window_expires(self):
        self.limiter.check("alice", now=100); self.limiter.check("alice", now=101)
        self.assertTrue(self.limiter.check("alice", now=111)["allowed"])
    def test_keys_are_isolated(self):
        self.limiter.check("alice", now=100); self.limiter.check("alice", now=101)
        self.assertTrue(self.limiter.check("bob", now=102)["allowed"])
    def test_invalid_keys_rejected(self):
        for key in ("", "   ", "x" * 129, None):
            with self.subTest(key=key), self.assertRaises(ValueError): self.limiter.check(key, now=100)
    def test_bad_configuration_rejected(self):
        with self.assertRaises(ValueError): SlidingWindowLimiter(":memory:", limit=0)
    def test_concurrent_requests_never_exceed_limit(self):
        limiter = SlidingWindowLimiter(str(Path(self.temp.name) / "concurrent.db"), limit=3, window_seconds=60)
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=12) as pool:
            results = list(pool.map(lambda _: limiter.check("shared", now=100), range(12)))
        self.assertEqual(sum(result["allowed"] for result in results), 3)

if __name__ == "__main__": unittest.main()
