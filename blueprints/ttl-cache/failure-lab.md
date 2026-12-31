# Failure lab

Use synthetic local data only.

## Exercise 1 — Boundary condition
Choose the smallest or largest allowed input and test the behaviour immediately outside that boundary.

**Observe:** Does the component reject invalid input or enter an inconsistent state?

**Diagnose and recover:** Trace validation and state transitions. Add a regression test before changing the implementation.

## Exercise 2 — Repeated or concurrent operation
Repeat the same operation and, where relevant, run competing calls.

**Observe:** Look for stale state, duplicate work, race conditions or unbounded resource use.

**Diagnose and recover:** Identify the state owner and synchronisation boundary. Document guarantees that cannot be made by this local implementation.
