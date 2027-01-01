import java.util.concurrent.atomic.AtomicLong;

public final class CircuitBreakerTest {
    public static void main(String[] args) {
        AtomicLong now = new AtomicLong(0);
        CircuitBreaker breaker = new CircuitBreaker(2, 100, now::get);
        check(breaker.allowRequest(), "closed permits calls");
        breaker.recordFailure();
        breaker.recordFailure();
        check(breaker.state() == CircuitBreaker.State.OPEN, "threshold opens circuit");
        check(!breaker.allowRequest(), "open rejects calls during cooldown");
        now.set(100);
        check(breaker.allowRequest(), "cooldown allows probe");
        check(!breaker.allowRequest(), "only one probe is allowed");
        breaker.recordSuccess();
        check(breaker.state() == CircuitBreaker.State.CLOSED, "successful probe closes circuit");
        breaker.recordFailure();
        check(breaker.state() == CircuitBreaker.State.CLOSED, "failure counter reset after success");
        expectFailure(() -> new CircuitBreaker(0, 10), "invalid threshold");
        System.out.println("CircuitBreakerTest: all checks passed");
    }
    private static void check(boolean value, String message) { if (!value) throw new AssertionError(message); }
    private static void expectFailure(Runnable action, String message) {
        try { action.run(); throw new AssertionError(message + " should fail"); }
        catch (IllegalArgumentException expected) { }
    }
}
