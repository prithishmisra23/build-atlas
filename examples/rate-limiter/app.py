"""SQLite-backed sliding-window rate limiter demo."""
from __future__ import annotations
import argparse, json, sqlite3, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

class SlidingWindowLimiter:
    def __init__(self, database: str, limit: int = 5, window_seconds: int = 60):
        if limit < 1 or window_seconds < 1:
            raise ValueError("limit and window_seconds must be positive")
        self.database, self.limit, self.window_seconds = database, limit, window_seconds
        with self._connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS rate_events (id INTEGER PRIMARY KEY, client_key TEXT NOT NULL, occurred_at REAL NOT NULL)")
            db.execute("CREATE INDEX IF NOT EXISTS idx_rate_events_key_time ON rate_events(client_key, occurred_at)")

    def _connect(self):
        db = sqlite3.connect(self.database, timeout=5, isolation_level=None)
        db.execute("PRAGMA busy_timeout=5000")
        return db

    def check(self, key: str, now: float | None = None) -> dict:
        if not isinstance(key, str) or not key.strip() or len(key) > 128:
            raise ValueError("key must contain 1-128 non-whitespace characters")
        current = time.time() if now is None else float(now)
        cutoff = current - self.window_seconds
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            db.execute("DELETE FROM rate_events WHERE occurred_at <= ?", (cutoff - self.window_seconds,))
            rows = db.execute("SELECT occurred_at FROM rate_events WHERE client_key = ? AND occurred_at > ? ORDER BY occurred_at", (key, cutoff)).fetchall()
            allowed = len(rows) < self.limit
            retry_after = 0
            if allowed:
                db.execute("INSERT INTO rate_events(client_key, occurred_at) VALUES (?, ?)", (key, current))
                remaining = self.limit - len(rows) - 1
            else:
                retry_after = max(1, int(rows[0][0] + self.window_seconds - current + 0.999))
                remaining = 0
            db.execute("COMMIT")
            return {"allowed": allowed, "limit": self.limit, "remaining": remaining, "retry_after": retry_after}
        except Exception:
            if db.in_transaction:
                db.execute("ROLLBACK")
            raise
        finally:
            db.close()

def make_handler(limiter: SlidingWindowLimiter):
    class Handler(BaseHTTPRequestHandler):
        server_version = "BuildAtlasRateLimiter/0.1"
        def do_POST(self):
            if urlparse(self.path).path != "/check":
                self._send(404, {"error": "not_found"}); return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if length < 1 or length > 2048:
                    self._send(413, {"error": "invalid_body_size"}); return
                payload = json.loads(self.rfile.read(length))
                if not isinstance(payload, dict):
                    raise ValueError("JSON body must be an object")
                result = limiter.check(payload.get("key"))
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self._send(400, {"error": "invalid_request", "message": str(exc)}); return
            self._send(200 if result["allowed"] else 429, result)
        def _send(self, status, payload):
            body = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers(); self.wfile.write(body)
        def log_message(self, fmt, *args): return
    return Handler

def main():
    parser = argparse.ArgumentParser(description="Build Atlas sliding-window rate limiter")
    parser.add_argument("--host", default="127.0.0.1"); parser.add_argument("--port", type=int, default=8001)
    parser.add_argument("--db", default="rate-events.sqlite3"); parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--window", type=int, default=60); args = parser.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), make_handler(SlidingWindowLimiter(args.db, args.limit, args.window)))
    print(f"Rate limiter listening on http://{args.host}:{args.port}")
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__ == "__main__": main()
