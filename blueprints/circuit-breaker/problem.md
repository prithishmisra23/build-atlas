# Problem

A failing dependency can consume threads and amplify an outage when callers keep retrying it.

## Constraints
Start with a local, deterministic implementation. Keep the example small enough to inspect, and avoid external services unless the blueprint explicitly requires them.

## Success metric
A learner can explain the design, run the tests, and reproduce the key edge cases.
