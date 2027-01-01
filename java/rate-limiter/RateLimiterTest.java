package atlas.ratelimiter;

public final class RateLimiterTest {
    public static void main(String[] args) throws Exception {
        var limiter = new SlidingWindowRateLimiter(2, 1_000_000_000L, 100);
        check(limiter.allow("alice"), "first request");
        check(limiter.allow("alice"), "second request");
        check(!limiter.allow("alice"), "third request rejected");
        check(limiter.allow("bob"), "keys isolated");

        var concurrent = new SlidingWindowRateLimiter(25, 10_000_000_000L, 10);
        var threads = new Thread[100];
        var accepted = new java.util.concurrent.atomic.AtomicInteger();
        for (int i = 0; i < threads.length; i++) {
            threads[i] = new Thread(() -> { if (concurrent.allow("shared")) accepted.incrementAndGet(); });
            threads[i].start();
        }
        for (Thread thread : threads) thread.join();
        check(accepted.get() == 25, "concurrent requests must respect limit");
        check(concurrent.trackedKeys() == 1, "one tracked key");
        System.out.println("RateLimiterTest: PASS");
    }
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
}
