# Verification

Run from `examples/circuit-breaker/`:

```bash
python -m unittest -v
```

## Required checks
- Happy-path behaviour matches the documented contract.
- Invalid and boundary inputs are tested.
- State transitions or aggregation results are deterministic.
- The threat model's assumptions are reflected in tests or explicit limitations.

## Verification boundary
Passing unit tests verifies this local teaching implementation only. It does not establish production readiness or distributed correctness.
