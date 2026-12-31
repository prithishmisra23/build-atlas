# Implementation plan

## Milestone 1 — Load and chunk

Read Markdown files from a local corpus directory. Split text into overlapping chunks and retain source filenames and stable chunk identifiers.

## Milestone 2 — Retrieve

Build a BM25-style lexical index using term frequency and inverse document frequency. Return the top-ranked chunks for a query and inspect the ranking.

## Milestone 3 — Grounded extractive answers

Select a sentence from the best-ranked chunk. Return the source and chunk identifier. Abstain when no meaningful evidence is retrieved or the score is below the configured threshold.

## Milestone 4 — Evaluate

Run the labelled JSON question set. Check expected source retrieval for answerable questions and abstention for the out-of-corpus question.

## Milestone 5 — Extend deliberately

Add semantic retrieval or a generator only behind a separate provider interface and compare it against the deterministic baseline.
