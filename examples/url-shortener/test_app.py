import tempfile
import unittest
from pathlib import Path
from app import LinkStore

class LinkStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = LinkStore(str(Path(self.tmp.name) / "test.sqlite3"))

    def tearDown(self):
        self.tmp.cleanup()

    def test_create_and_resolve(self):
        code = self.store.create("https://example.com/a?b=1")
        self.assertEqual(self.store.resolve(code), "https://example.com/a?b=1")
        self.assertEqual(self.store.stats(code)["clicks"], 1)

    def test_rejects_non_http_schemes(self):
        for url in ("javascript:alert(1)", "file:///etc/passwd", "not-a-url"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.store.create(url)

    def test_unknown_code_returns_none(self):
        self.assertIsNone(self.store.resolve("missing"))

    def test_rejects_oversized_url(self):
        with self.assertRaises(ValueError):
            self.store.create("https://example.com/" + "x" * 5000)

if __name__ == "__main__":
    unittest.main()
