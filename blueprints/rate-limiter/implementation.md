# Implementation plan

1. Define the limiter configuration and reject non-positive limits or windows.
2. Create the rate_events table and composite lookup index.
3. Implement an atomic transaction: remove sufficiently old rows, count active rows, then insert only if below quota.
4. Return the decision, remaining capacity and retry delay.
5. Add an HTTP POST /check endpoint with bounded request-body size.
6. Add deterministic tests using an injected timestamp.
7. Review the threat model before exposing any network interface.

Reference implementation: examples/rate-limiter/.
