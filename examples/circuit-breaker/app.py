"""Minimal circuit breaker with closed/open/half-open states."""
from threading import Lock

class CircuitOpenError(RuntimeError):
    pass

class CircuitBreaker:
    def __init__(self, failure_threshold=3, reset_timeout=10.0, clock=None):
        if failure_threshold < 1 or reset_timeout <= 0:
            raise ValueError("threshold and reset_timeout must be positive")
        import time
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.clock = clock or time.monotonic
        self.state = "closed"
        self.failures = 0
        self.opened_at = None
        self.probe_in_flight = False
        self._lock = Lock()

    def call(self, operation):
        with self._lock:
            now = self.clock()
            if self.state == "open":
                if now - self.opened_at < self.reset_timeout:
                    raise CircuitOpenError("circuit is open")
                self.state = "half-open"
            if self.state == "half-open":
                if self.probe_in_flight:
                    raise CircuitOpenError("half-open probe already in flight")
                self.probe_in_flight = True
        try:
            result = operation()
        except Exception:
            with self._lock:
                self.failures += 1
                self.state = "open"
                self.opened_at = self.clock()
                self.probe_in_flight = False
            raise
        with self._lock:
            self.failures = 0
            self.state = "closed"
            self.opened_at = None
            self.probe_in_flight = False
        return result
