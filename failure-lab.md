# Failure lab

Use the synthetic local corpus only.

## Exercise 1 — Stopword-only false positives

Ask an unrelated question that shares common words with the corpus, such as a question about an unrelated planet.

**Observe:** Does the retriever return a passage merely because both query and documents contain words such as "the" or "is"?

**Diagnose and recover:** Inspect tokenisation. Filter common stopwords and add an out-of-corpus regression case. Do not mistake a non-zero lexical score for evidence.

## Exercise 2 — Vocabulary mismatch

Ask a supported question using a synonym absent from the source text.

**Observe:** The lexical retriever may return no useful result.

**Diagnose and recover:** Document the limitation, add query expansion only with tests, or implement a separate semantic retriever and compare it against the baseline.

## What this teaches

Retrieval false positives, lexical mismatch, threshold calibration and why abstention needs explicit evaluation.
