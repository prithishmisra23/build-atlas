import java.util.ArrayDeque;
import java.util.HashMap;
import java.util.Map;
import java.util.function.LongSupplier;

/** Thread-safe in-memory sliding-window limiter using a monotonic clock. */
public final class RateLimiter {
    private final int limit;
    private final long windowNanos;
    private final LongSupplier clock;
    private final Map<String, ArrayDeque<Long>> events = new HashMap<>();

    public RateLimiter(int limit, long windowNanos) {
        this(limit, windowNanos, System::nanoTime);
    }

    RateLimiter(int limit, long windowNanos, LongSupplier clock) {
        if (limit <= 0 || windowNanos <= 0) throw new IllegalArgumentException("limit and window must be positive");
        this.limit = limit;
        this.windowNanos = windowNanos;
        this.clock = clock;
    }

    /** Returns true and records the request when capacity remains. */
    public synchronized boolean allow(String key) {
        if (key == null || key.isBlank()) throw new IllegalArgumentException("key must not be blank");
        long now = clock.getAsLong();
        ArrayDeque<Long> queue = events.computeIfAbsent(key, ignored -> new ArrayDeque<>());
        long cutoff = now - windowNanos;
        while (!queue.isEmpty() && queue.peekFirst() <= cutoff) queue.removeFirst();
        if (queue.size() >= limit) return false;
        queue.addLast(now);
        if (queue.isEmpty()) events.remove(key);
        return true;
    }

    public synchronized int activeCount(String key) {
        ArrayDeque<Long> queue = events.get(key);
        if (queue == null) return 0;
        long cutoff = clock.getAsLong() - windowNanos;
        while (!queue.isEmpty() && queue.peekFirst() <= cutoff) queue.removeFirst();
        if (queue.isEmpty()) events.remove(key);
        return queue.size();
    }
}
