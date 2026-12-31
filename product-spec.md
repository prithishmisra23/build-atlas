# Product specification

## User stories

- A learner can load a directory of Markdown documents.
- A learner can inspect ranked passages for a question.
- A learner can receive an extractive answer with source and chunk identifiers.
- A learner can see an explicit abstention when the corpus contains no evidence.
- A learner can run a repeatable evaluation dataset.

## Functional requirements

Markdown ingestion, overlapping chunking, lexical ranking, sentence extraction, source attribution, abstention and evaluation.

## Non-functional requirements

Deterministic output, no external service dependency, clear failure behaviour and reproducible tests.

## Acceptance criteria

- Every non-abstained answer identifies the selected source and chunk.
- A query with no meaningful lexical evidence returns an abstention with no citations.
- The evaluation command checks expected source retrieval and abstention.
- Unit tests run with Python's standard library only.

## Out of scope for the baseline

PDF parsing, embeddings, vector databases, LLM answer generation, authentication and multi-tenant access control. These are extension work, not silently assumed capabilities.
