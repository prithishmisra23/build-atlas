"""Thread-safe in-memory TTL + LRU cache teaching example."""
from collections import OrderedDict
from threading import RLock
from time import monotonic

class TTLCache:
    def __init__(self, maxsize: int = 128, clock=monotonic):
        if maxsize < 1:
            raise ValueError("maxsize must be positive")
        self.maxsize, self.clock = maxsize, clock
        self._items = OrderedDict()
        self._lock = RLock()

    def set(self, key, value, ttl: float):
        if ttl <= 0:
            raise ValueError("ttl must be positive")
        if value is None:
            raise ValueError("None is reserved for cache misses")
        with self._lock:
            self._items.pop(key, None)
            self._items[key] = (value, self.clock() + ttl)
            self._purge_expired()
            while len(self._items) > self.maxsize:
                self._items.popitem(last=False)

    def get(self, key):
        with self._lock:
            item = self._items.get(key)
            if item is None:
                return None
            value, expires_at = item
            if expires_at <= self.clock():
                del self._items[key]
                return None
            self._items.move_to_end(key)
            return value

    def _purge_expired(self):
        now = self.clock()
        for key, (_, expires_at) in list(self._items.items()):
            if expires_at <= now:
                del self._items[key]

    def __len__(self):
        with self._lock:
            self._purge_expired()
            return len(self._items)
