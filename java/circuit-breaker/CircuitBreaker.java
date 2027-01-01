package atlas.circuitbreaker;

import java.time.Duration;
import java.util.Objects;
import java.util.function.LongSupplier;

/** Synchronous circuit breaker with one half-open probe at a time. */
public final class CircuitBreaker {
    public enum State { CLOSED, OPEN, HALF_OPEN }
    private final int failureThreshold;
    private final long recoveryNanos;
    private final LongSupplier clock;
    private State state = State.CLOSED;
    private int failures;
    private long openedAt;
    private boolean probeInFlight;

    public CircuitBreaker(int failureThreshold, Duration recovery, LongSupplier clock) {
        if (failureThreshold < 1 || recovery.isNegative() || recovery.isZero())
            throw new IllegalArgumentException("threshold and recovery must be positive");
        this.failureThreshold = failureThreshold;
        this.recoveryNanos = recovery.toNanos();
        this.clock = Objects.requireNonNull(clock);
    }

    public synchronized boolean tryAcquire() {
        if (state == State.CLOSED) return true;
        if (state == State.OPEN) {
            if (clock.getAsLong() - openedAt < recoveryNanos) return false;
            state = State.HALF_OPEN;
        }
        if (probeInFlight) return false;
        probeInFlight = true;
        return true;
    }

    public synchronized void recordSuccess() {
        if (state == State.HALF_OPEN && !probeInFlight)
            throw new IllegalStateException("no half-open probe is in flight");
        failures = 0;
        state = State.CLOSED;
        probeInFlight = false;
    }

    public synchronized void recordFailure() {
        if (state == State.HALF_OPEN) {
            state = State.OPEN;
            openedAt = clock.getAsLong();
            probeInFlight = false;
            return;
        }
        failures++;
        if (failures >= failureThreshold) {
            state = State.OPEN;
            openedAt = clock.getAsLong();
        }
    }

    public synchronized State state() { return state; }
}
