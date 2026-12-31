# Implementation plan

## Milestone 1 — Ingest and index
Parse a small set of text/PDF documents, split into chunks, and store embeddings with source metadata.

## Milestone 2 — Retrieve
Implement top-k retrieval and inspect retrieved passages for representative questions.

## Milestone 3 — Grounded answers
Generate answers only from retrieved context and include stable source references. Add an explicit insufficient-evidence response.

## Milestone 4 — Evaluate and secure
Create a small labelled question set, measure retrieval quality, enforce access filters, and test deletion.
