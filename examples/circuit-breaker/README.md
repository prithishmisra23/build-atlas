# Circuit Breaker

A small resilience pattern that moves through closed, open and half-open states. It blocks calls during the cooldown and permits one recovery probe after the timeout.

```bash
python -m unittest -v
```

This is a teaching implementation, not a complete production breaker. It has no rolling time window, metrics, per-destination isolation, async API or distributed state. The caller owns timeout and cancellation policy.
