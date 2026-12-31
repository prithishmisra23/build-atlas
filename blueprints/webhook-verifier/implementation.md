# Implementation plan

## Milestone 1 — Define the contract
Specify input types, return values, errors and resource bounds.

## Milestone 2 — Implement the core
Sign exact raw bytes with timestamp, verify before JSON parsing, enforce freshness, then add event-id deduplication as an extension.

## Milestone 3 — Verify boundaries
Add tests for empty values, invalid configuration, boundary transitions and repeated operations.

## Milestone 4 — Review operational limits
Document what the implementation does not guarantee and what production extensions require.
