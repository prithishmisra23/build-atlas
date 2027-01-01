import java.util.concurrent.atomic.AtomicLong;

public final class TtlLruCacheTest {
    public static void main(String[] args) {
        AtomicLong now = new AtomicLong(10);
        TtlLruCache<String, Integer> cache = new TtlLruCache<>(2, 50, now::get);
        cache.put("a", 1); cache.put("b", 2);
        check(cache.get("a").orElseThrow() == 1, "read value");
        cache.put("c", 3);
        check(cache.get("b").isEmpty(), "least recently used entry evicted");
        check(cache.get("a").orElseThrow() == 1, "recently accessed entry retained");
        now.set(60);
        check(cache.get("a").isEmpty(), "entry expires at TTL boundary");
        check(cache.size() == 0, "expired entries purged");
        expectFailure(() -> new TtlLruCache<>(0, 1), "invalid capacity");
        System.out.println("TtlLruCacheTest: all checks passed");
    }
    private static void check(boolean value, String message) { if (!value) throw new AssertionError(message); }
    private static void expectFailure(Runnable action, String message) {
        try { action.run(); throw new AssertionError(message + " should fail"); }
        catch (IllegalArgumentException expected) { }
    }
}
