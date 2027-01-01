import unittest
from app import sign, verify

class WebhookTests(unittest.TestCase):
    def test_valid_signature(self):
        secret=b"test-secret"; body=b'{"event":"invoice.paid"}'; ts=1000
        self.assertTrue(verify(secret, ts, body, sign(secret, ts, body), now=1000))

    def test_tampered_body_rejected(self):
        secret=b"s"; ts=10; body=b"original"
        self.assertFalse(verify(secret, ts, b"changed", sign(secret, ts, body), now=10))

    def test_stale_timestamp_rejected(self):
        secret=b"s"; ts=10; body=b"event"
        self.assertFalse(verify(secret, ts, body, sign(secret, ts, body), now=999, tolerance=30))

    def test_invalid_timestamp_is_rejected(self):
        self.assertFalse(verify(b"s", "not-a-timestamp", b"event", "bad", now=10))
        self.assertFalse(verify(b"s", True, b"event", "bad", now=10))

    def test_invalid_timestamp_returns_false(self):
        self.assertFalse(verify(b"s", "not-a-timestamp", b"event", "deadbeef", now=10))

    def test_negative_tolerance_returns_false(self):
        self.assertFalse(verify(b"s", 10, b"event", "deadbeef", now=10, tolerance=-1))

    def test_prefixed_signature_supported(self):
        secret=b"s"; ts=10; body=b"event"
        self.assertTrue(verify(secret, ts, body, "sha256="+sign(secret, ts, body), now=10))

if __name__ == "__main__": unittest.main()
