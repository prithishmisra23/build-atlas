# Failure lab

Use synthetic documents only.

## Exercise 1 — Prompt injection in retrieved content
Add a document containing text that attempts to override system behaviour.

## Observe
Check whether the application treats retrieved text as untrusted evidence rather than executable instructions.

## Diagnose and recover
Trace prompt construction and enforce separation between trusted instructions and retrieved content. Add a regression test.

## What this teaches
Prompt injection, trust boundaries, retrieval security, and defence in depth.
