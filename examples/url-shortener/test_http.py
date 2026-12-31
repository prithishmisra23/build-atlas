import json
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from app import LinkStore, make_handler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class HttpApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.store = LinkStore(str(Path(cls.tmp.name) / "http.sqlite3"))
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(cls.store, "http://localhost"))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"
        cls.client = build_opener(NoRedirect)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)
        cls.tmp.cleanup()

    def test_create_endpoint_returns_short_url(self):
        request = Request(self.base + "/api/links", data=json.dumps({"url": "https://example.com/path"}).encode(), headers={"Content-Type": "application/json"}, method="POST")
        response = self.client.open(request)
        payload = json.loads(response.read())
        self.assertEqual(response.status, 201)
        self.assertTrue(payload["short_url"].startswith("http://localhost/"))

    def test_redirect_endpoint_returns_location(self):
        code = self.store.create("https://example.org/target")
        try:
            self.client.open(self.base + "/" + code)
        except HTTPError as response:
            self.assertEqual(response.code, 302)
            self.assertEqual(response.headers["Location"], "https://example.org/target")
        else:
            self.fail("Expected a redirect response")

    def test_invalid_payload_returns_400(self):
        request = Request(self.base + "/api/links", data=b'{"url":"javascript:alert(1)"}', headers={"Content-Type": "application/json"}, method="POST")
        try:
            self.client.open(request)
        except HTTPError as response:
            self.assertEqual(response.code, 400)
        else:
            self.fail("Expected HTTP 400")

if __name__ == "__main__":
    unittest.main()
