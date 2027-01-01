package atlas.ratelimiter;

import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.Map;
import java.util.Objects;

/** Thread-safe per-key sliding-window limiter using a monotonic clock. */
public final class SlidingWindowRateLimiter {
    private final int limit;
    private final long windowNanos;
    private final int maxKeys;
    private final Map<String, ArrayDeque<Long>> events = new HashMap<>();

    public SlidingWindowRateLimiter(int limit, long windowNanos, int maxKeys) {
        if (limit < 1 || windowNanos < 1 || maxKeys < 1) {
            throw new IllegalArgumentException("limit, window and maxKeys must be positive");
        }
        this.limit = limit;
        this.windowNanos = windowNanos;
        this.maxKeys = maxKeys;
    }

    public synchronized boolean allow(String key) {
        Objects.requireNonNull(key, "key");
        long now = System.nanoTime();
        ArrayDeque<Long> queue = events.get(key);
        if (queue == null) {
            if (events.size() >= maxKeys) {
                evictOldestIdleKey(now);
                if (events.size() >= maxKeys) return false;
            }
            queue = new ArrayDeque<>();
            events.put(key, queue);
        }
        while (!queue.isEmpty() && now - queue.peekFirst() >= windowNanos) {
            queue.removeFirst();
        }
        if (queue.size() >= limit) return false;
        queue.addLast(now);
        return true;
    }

    private void evictOldestIdleKey(long now) {
        String candidate = null;
        long oldest = Long.MAX_VALUE;
        for (var entry : events.entrySet()) {
            ArrayDeque<Long> q = entry.getValue();
            while (!q.isEmpty() && now - q.peekFirst() >= windowNanos) q.removeFirst();
            if (q.isEmpty() && entry.getKey().hashCode() < oldest) {
                candidate = entry.getKey();
                oldest = entry.getKey().hashCode();
            }
        }
        if (candidate != null) events.remove(candidate);
    }

    public synchronized int trackedKeys() { return events.size(); }
}
