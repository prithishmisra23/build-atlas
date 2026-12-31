import json
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from app import SlidingWindowLimiter, make_handler

class RateLimiterHTTPTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        limiter = SlidingWindowLimiter(str(Path(self.temp.name) / "http.db"), limit=1, window_seconds=60)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(limiter))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/check"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.temp.cleanup()

    def post(self, body):
        request = Request(self.url, data=body, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urlopen(request, timeout=3) as response:
                return response.status, json.loads(response.read())
        except HTTPError as error:
            return error.code, json.loads(error.read())

    def test_allowed_then_rate_limited(self):
        self.assertEqual(self.post(b'{"key":"client-a"}')[0], 200)
        status, payload = self.post(b'{"key":"client-a"}')
        self.assertEqual(status, 429)
        self.assertFalse(payload["allowed"])

    def test_non_object_json_is_rejected(self):
        self.assertEqual(self.post(b'["not","an","object"]')[0], 400)

    def test_invalid_json_is_rejected(self):
        self.assertEqual(self.post(b'{broken')[0], 400)

    def test_oversized_body_is_rejected(self):
        self.assertEqual(self.post(b"x" * 2049)[0], 413)

if __name__ == "__main__":
    unittest.main()
