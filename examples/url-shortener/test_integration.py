"""HTTP + SQLite integration tests, including persistence across store instances."""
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


class ShortenerIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.database = str(Path(self.temp.name) / "links.db")
        self.store = LinkStore(self.database)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(self.store, "http://atlas.test"))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"
        self.client = build_opener(NoRedirect)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=3)
        self.temp.cleanup()

    def test_create_stats_and_redirect_form_one_http_sqlite_flow(self):
        request = Request(
            self.base + "/api/links",
            data=json.dumps({"url": "https://example.net/resource"}).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        response = self.client.open(request)
        self.assertEqual(response.status, 201)
        created = json.loads(response.read())
        code = created["code"]

        stats = json.loads(self.client.open(self.base + f"/api/links/{code}").read())
        self.assertEqual(stats["destination"], "https://example.net/resource")
        self.assertEqual(stats["clicks"], 0)

        with self.assertRaises(HTTPError) as caught:
            self.client.open(self.base + f"/{code}")
        self.assertEqual(caught.exception.code, 302)
        self.assertEqual(caught.exception.headers["Location"], "https://example.net/resource")

        stats = json.loads(self.client.open(self.base + f"/api/links/{code}").read())
        self.assertEqual(stats["clicks"], 1)

    def test_mapping_survives_store_reconstruction(self):
        code = self.store.create("https://example.net/durable")
        reopened = LinkStore(self.database)
        self.assertEqual(reopened.resolve(code), "https://example.net/durable")


if __name__ == "__main__":
    unittest.main()
