package atlas.retrypolicy;

import java.time.Duration;
import java.util.Objects;
import java.util.function.DoubleSupplier;

/** Computes capped exponential retry delays with injectable jitter. */
public final class RetryPolicy {
    private final Duration base;
    private final Duration cap;
    private final double jitterFraction;
    private final DoubleSupplier random;

    public RetryPolicy(Duration base, Duration cap, double jitterFraction, DoubleSupplier random) {
        this.base = Objects.requireNonNull(base);
        this.cap = Objects.requireNonNull(cap);
        this.random = Objects.requireNonNull(random);
        if (base.isNegative() || base.isZero() || cap.compareTo(base) < 0)
            throw new IllegalArgumentException("require 0 < base <= cap");
        if (jitterFraction < 0 || jitterFraction > 1)
            throw new IllegalArgumentException("jitterFraction must be in [0, 1]");
        this.jitterFraction = jitterFraction;
    }

    public Duration delay(int failedAttempts) {
        if (failedAttempts < 1) throw new IllegalArgumentException("failedAttempts must be >= 1");
        long multiplier = 1L << Math.min(failedAttempts - 1, 62);
        long raw;
        try { raw = Math.multiplyExact(base.toNanos(), multiplier); }
        catch (ArithmeticException overflow) { raw = Long.MAX_VALUE; }
        long capped = Math.min(raw, cap.toNanos());
        double sample = random.getAsDouble();
        if (!(sample >= 0.0 && sample < 1.0)) throw new IllegalStateException("random sample must be in [0,1)");
        double factor = 1.0 - jitterFraction + (2.0 * jitterFraction * sample);
        return Duration.ofNanos(Math.min(cap.toNanos(), Math.max(0L, (long) (capped * factor))));
    }

    public boolean shouldRetry(int failedAttempts, int maxAttempts, boolean retryableFailure) {
        if (maxAttempts < 1) throw new IllegalArgumentException("maxAttempts must be >= 1");
        return retryableFailure && failedAttempts < maxAttempts;
    }
}
