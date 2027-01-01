import java.util.concurrent.atomic.AtomicLong;

public final class RateLimiterTest {
    public static void main(String[] args) {
        AtomicLong now = new AtomicLong(1_000);
        RateLimiter limiter = new RateLimiter(2, 100, now::get);
        check(limiter.allow("user-1"), "first request");
        check(limiter.allow("user-1"), "second request");
        check(!limiter.allow("user-1"), "third request rejected");
        check(limiter.allow("user-2"), "keys are isolated");
        now.set(1_101);
        check(limiter.allow("user-1"), "expired events are pruned");
        check(limiter.activeCount("user-1") == 1, "active count");
        expectFailure(() -> new RateLimiter(0, 10), "invalid limit");
        expectFailure(() -> limiter.allow(" "), "blank key");
        System.out.println("RateLimiterTest: all checks passed");
    }
    private static void check(boolean value, String message) { if (!value) throw new AssertionError(message); }
    private static void expectFailure(Runnable action, String message) {
        try { action.run(); throw new AssertionError(message + " should fail"); }
        catch (IllegalArgumentException expected) { }
    }
}
