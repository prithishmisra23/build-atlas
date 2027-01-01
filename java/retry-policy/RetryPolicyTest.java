package atlas.retrypolicy;

import java.time.Duration;

public final class RetryPolicyTest {
    public static void main(String[] args) {
        var noJitter = new RetryPolicy(Duration.ofMillis(100), Duration.ofSeconds(1), 0, () -> 0.5);
        check(noJitter.delay(1).equals(Duration.ofMillis(100)), "first delay");
        check(noJitter.delay(2).equals(Duration.ofMillis(200)), "doubles");
        check(noJitter.delay(20).equals(Duration.ofSeconds(1)), "caps");
        check(noJitter.shouldRetry(1, 3, true), "retryable and under max");
        check(!noJitter.shouldRetry(3, 3, true), "attempt limit");
        check(!noJitter.shouldRetry(1, 3, false), "non-retryable");
        var jitter = new RetryPolicy(Duration.ofMillis(100), Duration.ofSeconds(1), 0.5, () -> 0.0);
        check(jitter.delay(1).equals(Duration.ofMillis(50)), "lower jitter bound");
        System.out.println("RetryPolicyTest: PASS");
    }
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }
}
