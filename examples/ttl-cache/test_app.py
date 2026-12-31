import unittest
from app import TTLCache

class CacheTests(unittest.TestCase):
    def test_ttl_expiration(self):
        now = [10.0]
        cache = TTLCache(clock=lambda: now[0])
        cache.set("k", "v", 2)
        self.assertEqual(cache.get("k"), "v")
        now[0] = 12.0
        self.assertIsNone(cache.get("k"))

    def test_lru_eviction(self):
        cache = TTLCache(maxsize=2)
        cache.set("a", 1, 100)
        cache.set("b", 2, 100)
        self.assertEqual(cache.get("a"), 1)
        cache.set("c", 3, 100)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 1)

    def test_invalid_ttl_and_capacity(self):
        with self.assertRaises(ValueError): TTLCache(0)
        with self.assertRaises(ValueError): TTLCache().set("x", 1, 0)

    def test_none_is_reserved_for_miss(self):
        with self.assertRaises(ValueError): TTLCache().set("x", None, 5)

if __name__ == "__main__": unittest.main()
