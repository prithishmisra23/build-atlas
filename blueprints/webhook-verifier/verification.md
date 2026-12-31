# Verification

Run from `examples/webhook-verifier/`:

```bash
python -m unittest -v
```

## Required checks
- Happy-path behaviour matches the documented contract.
- Invalid and boundary inputs are tested.
- Results are deterministic.
- Threat-model assumptions are reflected in tests or explicit limitations.

## Verification boundary
Passing unit tests verifies this local teaching implementation only. It does not establish production readiness.
