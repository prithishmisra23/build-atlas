import java.util.function.LongSupplier;

/** Minimal thread-safe circuit breaker with a single half-open probe. */
public final class CircuitBreaker {
    public enum State { CLOSED, OPEN, HALF_OPEN }
    private final int failureThreshold;
    private final long openDurationNanos;
    private final LongSupplier clock;
    private State state = State.CLOSED;
    private int failures;
    private long openedAt;
    private boolean probeInFlight;

    public CircuitBreaker(int failureThreshold, long openDurationNanos) {
        this(failureThreshold, openDurationNanos, System::nanoTime);
    }

    CircuitBreaker(int failureThreshold, long openDurationNanos, LongSupplier clock) {
        if (failureThreshold <= 0 || openDurationNanos <= 0)
            throw new IllegalArgumentException("threshold and open duration must be positive");
        this.failureThreshold = failureThreshold;
        this.openDurationNanos = openDurationNanos;
        this.clock = clock;
    }

    /** Whether a call may proceed. Exactly one caller can claim a half-open probe. */
    public synchronized boolean allowRequest() {
        if (state == State.OPEN) {
            if (clock.getAsLong() - openedAt < openDurationNanos) return false;
            state = State.HALF_OPEN;
        }
        if (state == State.HALF_OPEN) {
            if (probeInFlight) return false;
            probeInFlight = true;
        }
        return true;
    }

    public synchronized void recordSuccess() {
        if (state == State.HALF_OPEN && !probeInFlight)
            throw new IllegalStateException("no half-open probe is in flight");
        state = State.CLOSED;
        failures = 0;
        probeInFlight = false;
    }

    public synchronized void recordFailure() {
        if (state == State.HALF_OPEN) {
            if (!probeInFlight) throw new IllegalStateException("no half-open probe is in flight");
            open();
            return;
        }
        if (state == State.CLOSED && ++failures >= failureThreshold) open();
    }

    public synchronized State state() { return state; }
    private void open() {
        state = State.OPEN;
        openedAt = clock.getAsLong();
        probeInFlight = false;
    }
}
