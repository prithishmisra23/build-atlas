"""Durable SQLite job queue for learning retries, leases and idempotency."""
from __future__ import annotations
import json, sqlite3, time, uuid

class JobQueue:
    def __init__(self, database: str, max_attempts: int = 3, lease_seconds: int = 30):
        if max_attempts < 1 or lease_seconds < 1:
            raise ValueError("max_attempts and lease_seconds must be positive")
        self.database, self.max_attempts, self.lease_seconds = database, max_attempts, lease_seconds
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY, idempotency_key TEXT UNIQUE, payload TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('queued','running','succeeded','dead')),
                attempts INTEGER NOT NULL DEFAULT 0, available_at REAL NOT NULL, lease_until REAL,
                worker_id TEXT, last_error TEXT, created_at REAL NOT NULL, updated_at REAL NOT NULL
            )""")
            db.execute("CREATE INDEX IF NOT EXISTS idx_jobs_ready ON jobs(status, available_at, created_at)")

    def _connect(self):
        db = sqlite3.connect(self.database, timeout=5, isolation_level=None)
        db.execute("PRAGMA busy_timeout=5000")
        return db

    def enqueue(self, payload: dict, idempotency_key: str | None = None, now: float | None = None) -> str:
        if not isinstance(payload, dict):
            raise ValueError("payload must be a JSON object")
        if idempotency_key is not None and (not idempotency_key.strip() or len(idempotency_key) > 128):
            raise ValueError("idempotency_key must contain 1-128 characters")
        current = time.time() if now is None else float(now)
        job_id = str(uuid.uuid4())
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            if idempotency_key:
                existing = db.execute("SELECT id FROM jobs WHERE idempotency_key=?", (idempotency_key,)).fetchone()
                if existing:
                    db.execute("COMMIT")
                    return str(existing[0])
            db.execute("INSERT INTO jobs(id,idempotency_key,payload,status,available_at,created_at,updated_at) VALUES(?,?,?,'queued',?,?,?)",
                       (job_id,idempotency_key,json.dumps(payload,separators=(",",":")),current,current,current))
            db.execute("COMMIT")
            return job_id
        except Exception:
            if db.in_transaction: db.execute("ROLLBACK")
            raise
        finally: db.close()

    def claim(self, worker_id: str, now: float | None = None) -> dict | None:
        if not isinstance(worker_id, str) or not worker_id.strip() or len(worker_id) > 128:
            raise ValueError("worker_id must contain 1-128 characters")
        current = time.time() if now is None else float(now)
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            db.execute("""UPDATE jobs SET
                status=CASE WHEN attempts >= ? THEN 'dead' ELSE 'queued' END,
                worker_id=NULL,lease_until=NULL,
                last_error=CASE WHEN attempts >= ? THEN 'lease expired at maximum attempts' ELSE last_error END,
                updated_at=? WHERE status='running' AND lease_until <= ?""",
                (self.max_attempts,self.max_attempts,current,current))
            row = db.execute("SELECT id,payload,attempts FROM jobs WHERE status='queued' AND available_at <= ? ORDER BY created_at,id LIMIT 1", (current,)).fetchone()
            if row is None:
                db.execute("COMMIT"); return None
            job_id,payload,attempts = row
            lease_until = current + self.lease_seconds
            db.execute("UPDATE jobs SET status='running',attempts=attempts+1,worker_id=?,lease_until=?,updated_at=? WHERE id=?",
                       (worker_id,lease_until,current,job_id))
            db.execute("COMMIT")
            return {"id":job_id,"payload":json.loads(payload),"attempt":attempts+1,"worker_id":worker_id,"lease_until":lease_until}
        except Exception:
            if db.in_transaction: db.execute("ROLLBACK")
            raise
        finally: db.close()

    def ack(self, job_id: str, worker_id: str, now: float | None = None) -> bool:
        current = time.time() if now is None else float(now)
        with self._connect() as db:
            cursor = db.execute("UPDATE jobs SET status='succeeded',lease_until=NULL,updated_at=? WHERE id=? AND status='running' AND worker_id=? AND lease_until > ?",
                                (current,job_id,worker_id,current))
            return cursor.rowcount == 1

    def fail(self, job_id: str, worker_id: str, error: str, now: float | None = None) -> str:
        current = time.time() if now is None else float(now)
        db = self._connect()
        try:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT attempts FROM jobs WHERE id=? AND status='running' AND worker_id=? AND lease_until > ?", (job_id,worker_id,current)).fetchone()
            if row is None:
                db.execute("ROLLBACK"); return "not-owned"
            attempts = row[0]
            if attempts >= self.max_attempts:
                db.execute("UPDATE jobs SET status='dead',worker_id=NULL,lease_until=NULL,last_error=?,updated_at=? WHERE id=?", (error[:1000],current,job_id))
                state = "dead"
            else:
                delay = min(300, 2 ** (attempts - 1))
                db.execute("UPDATE jobs SET status='queued',worker_id=NULL,lease_until=NULL,available_at=?,last_error=?,updated_at=? WHERE id=?",
                           (current+delay,error[:1000],current,job_id))
                state = "queued"
            db.execute("COMMIT")
            return state
        except Exception:
            if db.in_transaction: db.execute("ROLLBACK")
            raise
        finally: db.close()

    def get(self, job_id: str) -> dict | None:
        with self._connect() as db:
            row = db.execute("SELECT id,status,attempts,available_at,lease_until,worker_id,last_error,payload FROM jobs WHERE id=?", (job_id,)).fetchone()
        if row is None: return None
        return dict(zip(("id","status","attempts","available_at","lease_until","worker_id","last_error","payload"),row))
