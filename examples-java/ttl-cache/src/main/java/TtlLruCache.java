import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Optional;
import java.util.function.LongSupplier;

/** Synchronized TTL cache with access-order LRU eviction. */
public final class TtlLruCache<K, V> {
    private record Entry<V>(V value, long expiresAt) {}
    private final int capacity;
    private final long ttlNanos;
    private final LongSupplier clock;
    private final LinkedHashMap<K, Entry<V>> entries = new LinkedHashMap<>(16, 0.75f, true);

    public TtlLruCache(int capacity, long ttlNanos) {
        this(capacity, ttlNanos, System::nanoTime);
    }

    TtlLruCache(int capacity, long ttlNanos, LongSupplier clock) {
        if (capacity <= 0 || ttlNanos <= 0) throw new IllegalArgumentException("capacity and TTL must be positive");
        this.capacity = capacity;
        this.ttlNanos = ttlNanos;
        this.clock = clock;
    }

    public synchronized void put(K key, V value) {
        if (key == null || value == null) throw new IllegalArgumentException("key and value must not be null");
        long now = clock.getAsLong();
        entries.put(key, new Entry<>(value, now + ttlNanos));
        purgeExpired(now);
        while (entries.size() > capacity) {
            K eldest = entries.keySet().iterator().next();
            entries.remove(eldest);
        }
    }

    public synchronized Optional<V> get(K key) {
        Entry<V> entry = entries.get(key);
        if (entry == null) return Optional.empty();
        if (clock.getAsLong() >= entry.expiresAt()) {
            entries.remove(key);
            return Optional.empty();
        }
        return Optional.of(entry.value());
    }

    public synchronized int size() {
        purgeExpired(clock.getAsLong());
        return entries.size();
    }

    private void purgeExpired(long now) {
        entries.entrySet().removeIf(item -> now >= item.getValue().expiresAt());
    }
}
