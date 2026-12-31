# Implementation plan

## Milestone 1 — Define the contract
Specify input types, return values, errors and resource bounds.

## Milestone 2 — Implement the core
Implement states and transitions, add a cooldown and a single half-open probe, then test recovery and concurrent probes.

## Milestone 3 — Verify boundaries
Add tests for empty values, invalid configuration, boundary transitions and repeated operations.

## Milestone 4 — Review operational limits
Document what the implementation does not guarantee and what production extensions would require.
