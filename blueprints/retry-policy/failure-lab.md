# Failure lab

Use synthetic local data only.

## Exercise 1 — Boundary condition
Choose the smallest or largest allowed input and test behaviour immediately outside that boundary.

**Observe:** Does the component reject invalid input or enter an inconsistent state?

**Diagnose and recover:** Trace validation and state transitions. Add a regression test before changing the implementation.

## Exercise 2 — Repeated operation
Repeat the same operation under a transient failure or with conflicting configuration sources.

**Observe:** Look for duplicate side effects, retry amplification or unexpected precedence.

**Diagnose and recover:** Identify the retry/configuration policy and make the precedence or retry boundary explicit.
