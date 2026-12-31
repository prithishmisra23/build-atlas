"""Minimal URL shortener reference implementation using only Python's standard library."""
from __future__ import annotations
import argparse
import json
import os
import re
import secrets
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

CODE_RE = re.compile(r"^[A-Za-z0-9_-]{6,32}$")

class LinkStore:
    def __init__(self, database: str):
        self.database = database
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS links (
                code TEXT PRIMARY KEY,
                destination TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                clicks INTEGER NOT NULL DEFAULT 0
            )""")

    def _connect(self):
        db = sqlite3.connect(self.database, timeout=5)
        db.execute("PRAGMA journal_mode=WAL")
        return db

    @staticmethod
    def validate_url(destination: str) -> str:
        if not isinstance(destination, str) or len(destination) > 4096:
            raise ValueError("URL must be a string of at most 4096 characters")
        parsed = urlparse(destination)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("Only absolute HTTP and HTTPS URLs are accepted")
        if any(ord(ch) < 32 for ch in destination):
            raise ValueError("Control characters are not allowed")
        return destination

    def create(self, destination: str) -> str:
        destination = self.validate_url(destination)
        for _ in range(8):
            code = secrets.token_urlsafe(6).replace("-", "x").replace("_", "y")[:8]
            try:
                with self._connect() as db:
                    db.execute("INSERT INTO links(code, destination) VALUES (?, ?)", (code, destination))
                return code
            except sqlite3.IntegrityError:
                continue
        raise RuntimeError("Could not allocate a unique short code")

    def resolve(self, code: str) -> str | None:
        if not CODE_RE.fullmatch(code):
            return None
        with self._connect() as db:
            row = db.execute("SELECT destination FROM links WHERE code = ?", (code,)).fetchone()
            if row is None:
                return None
            db.execute("UPDATE links SET clicks = clicks + 1 WHERE code = ?", (code,))
            return str(row[0])

    def stats(self, code: str) -> dict | None:
        with self._connect() as db:
            row = db.execute("SELECT destination, clicks, created_at FROM links WHERE code = ?", (code,)).fetchone()
        if row is None:
            return None
        return {"code": code, "destination": row[0], "clicks": row[1], "created_at": row[2]}

def make_handler(store: LinkStore, public_base_url: str):
    class Handler(BaseHTTPRequestHandler):
        server_version = "BuildAtlasShortener/0.1"

        def _json(self, status: int, payload: dict):
            body = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            if self.path != "/api/links":
                self._json(404, {"error": "not_found"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length < 1 or length > 8192:
                    self._json(413, {"error": "invalid_body_size"})
                    return
                payload = json.loads(self.rfile.read(length))
                code = store.create(payload.get("url"))
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self._json(400, {"error": "invalid_url_or_json", "message": str(exc)})
                return
            self._json(201, {"code": code, "short_url": f"{public_base_url.rstrip('/')}/{code}"})

        def do_GET(self):
            if self.path.startswith("/api/links/"):
                code = self.path.removeprefix("/api/links/")
                data = store.stats(code)
                self._json(200, data) if data else self._json(404, {"error": "not_found"})
                return
            code = self.path.lstrip("/")
            destination = store.resolve(code) if code and "/" not in code else None
            if destination is None:
                self._json(404, {"error": "not_found"})
                return
            self.send_response(302)
            self.send_header("Location", destination)
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()

        def log_message(self, fmt, *args):
            if os.environ.get("ATLAS_ACCESS_LOG") == "1":
                super().log_message(fmt, *args)

    return Handler

def main():
    parser = argparse.ArgumentParser(description="Build Atlas URL shortener demo")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--db", default="atlas-links.sqlite3")
    parser.add_argument("--public-base-url", default="http://127.0.0.1:8000")
    args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), make_handler(LinkStore(args.db), args.public_base_url))
    print(f"Listening on http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
