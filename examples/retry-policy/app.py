"""Bounded retry helper with exponential backoff and injectable sleep/jitter."""
def retry_call(operation, retry_if, max_attempts=3, base_delay=0.1, max_delay=5.0,
               sleep=None, jitter=None):
    import time
    if max_attempts < 1 or base_delay < 0 or max_delay < 0:
        raise ValueError("attempts must be positive and delays non-negative")
    sleep = sleep or time.sleep
    jitter = jitter or (lambda delay: delay)
    last_error = None
    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except Exception as exc:
            last_error = exc
            if attempt == max_attempts or not retry_if(exc):
                raise
            raw_delay = min(max_delay, base_delay * (2 ** (attempt - 1)))
            delay = float(jitter(raw_delay))
            if delay < 0 or delay > max_delay:
                raise ValueError("jitter must return a delay between 0 and max_delay")
            sleep(delay)
    raise last_error
