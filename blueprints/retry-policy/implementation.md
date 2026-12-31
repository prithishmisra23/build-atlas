# Implementation plan

## Milestone 1 — Define the contract
Specify input types, return values, errors and resource bounds.

## Milestone 2 — Implement the core
Implement the retry loop, classify retryable exceptions, cap delays and attempts, then verify non-retryable failures escape immediately.

## Milestone 3 — Verify boundaries
Add tests for empty values, invalid configuration, boundary transitions and repeated operations.

## Milestone 4 — Review operational limits
Document what the implementation does not guarantee and what production extensions require.
