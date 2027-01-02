"""SQLite-backed idempotency store for safely replaying API operations."""
from __future__ import annotations

import json
import sqlite3
import time
import uuid
from contextlib import contextmanager
from pathlib import Path
from typing import Callable, Any


class IdempotencyConflict(ValueError):
    """The same key was reused for a different request."""


class RequestInProgress(RuntimeError):
    """Another worker currently owns this idempotency key."""


class IdempotencyStore:
    def __init__(self, database: str | Path, lease_seconds: float = 30.0):
        if lease_seconds <= 0:
            raise ValueError("lease_seconds must be positive")
        self.database = str(database)
        self.lease_seconds = lease_seconds
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS idempotency (
                    key TEXT PRIMARY KEY,
                    request_hash TEXT NOT NULL,
                    state TEXT NOT NULL CHECK(state IN ('processing', 'completed')),
                    owner TEXT,
                    lease_until REAL,
                    response_json TEXT,
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                )
            """)

    @contextmanager
    def _connect(self):
        db = sqlite3.connect(self.database, timeout=10, isolation_level=None)
        try:
            db.execute("PRAGMA busy_timeout=10000")
            yield db
        finally:
            db.close()

    def execute(self, key: str, request_hash: str,
                operation: Callable[[], Any]) -> Any:
        if not key or not key.strip():
            raise ValueError("key must be non-empty")
        if not request_hash or not request_hash.strip():
            raise ValueError("request_hash must be non-empty")
        now = time.time()
        owner = uuid.uuid4().hex
        with self._connect() as db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute(
                "SELECT request_hash, state, lease_until, response_json "
                "FROM idempotency WHERE key = ?", (key,)
            ).fetchone()
            if row is None:
                db.execute(
                    "INSERT INTO idempotency "
                    "(key, request_hash, state, owner, lease_until, created_at, updated_at) "
                    "VALUES (?, ?, 'processing', ?, ?, ?, ?)",
                    (key, request_hash, owner, now + self.lease_seconds, now, now),
                )
            else:
                saved_hash, state, lease_until, response_json = row
                if saved_hash != request_hash:
                    db.execute("ROLLBACK")
                    raise IdempotencyConflict("key already belongs to a different request")
                if state == "completed":
                    db.execute("COMMIT")
                    return json.loads(response_json)
                if lease_until is not None and lease_until > now:
                    db.execute("ROLLBACK")
                    raise RequestInProgress("another worker owns this request")
                db.execute(
                    "UPDATE idempotency SET owner=?, lease_until=?, updated_at=? WHERE key=?",
                    (owner, now + self.lease_seconds, now, key),
                )
            db.execute("COMMIT")

        try:
            result = operation()
            encoded = json.dumps(result, separators=(",", ":"), sort_keys=True)
        except Exception:
            with self._connect() as db:
                db.execute(
                    "DELETE FROM idempotency WHERE key=? AND owner=? AND state='processing'",
                    (key, owner),
                )
            raise

        with self._connect() as db:
            cursor = db.execute(
                "UPDATE idempotency SET state='completed', response_json=?, "
                "owner=NULL, lease_until=NULL, updated_at=? "
                "WHERE key=? AND owner=? AND state='processing'",
                (encoded, time.time(), key, owner),
            )
            if cursor.rowcount != 1:
                raise RequestInProgress("processing lease was lost before completion")
        return result
