package atlas.circuitbreaker;

import java.time.Duration;
import java.util.concurrent.atomic.AtomicLong;

public final class CircuitBreakerTest {
    public static void main(String[] args) {
        var now = new AtomicLong(0);
        var breaker = new CircuitBreaker(2, Duration.ofNanos(10), now::get);
        check(breaker.tryAcquire(), "closed permits");
        breaker.recordFailure();
        breaker.recordFailure();
        check(breaker.state() == CircuitBreaker.State.OPEN, "threshold opens");
        check(!breaker.tryAcquire(), "open rejects before recovery");
        now.set(10);
        check(breaker.tryAcquire(), "half-open probe admitted");
        check(!breaker.tryAcquire(), "only one probe");
        breaker.recordSuccess();
        check(breaker.state() == CircuitBreaker.State.CLOSED, "success closes");
        System.out.println("CircuitBreakerTest: PASS");
    }
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
}
