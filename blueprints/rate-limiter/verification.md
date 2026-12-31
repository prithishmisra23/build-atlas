# Verification

Run from the reference implementation directory:

    python -m unittest -v

Expected checks:
- The first N requests inside a window are allowed.
- The next request is denied with remaining=0.
- A request succeeds after the oldest event expires.
- Two different keys do not share quota.
- Empty, whitespace-only and overlong keys are rejected.
- A non-positive configuration is rejected.

For an HTTP smoke test, start the server and POST a JSON key to /check. Repeat until the configured quota is exhausted and confirm the status changes from 200 to 429.

These tests cover the included local implementation; they do not establish production suitability.
