# Problem

Webhook receivers need to verify that payloads came from a trusted sender and were not modified in transit.

## Constraints
Start with a local, deterministic implementation. Keep the example small enough to inspect, and avoid external services unless the blueprint explicitly requires them.

## Success metric
A learner can explain the design, run the tests, and reproduce the key edge cases.
