# Verification

Run from `examples/document-qa/`:

```bash
python -m unittest -v
python app.py evaluate
```

The evaluation dataset currently contains five cases: four answerable questions and one out-of-corpus question.

## Required checks

- Chunking retains source identifiers and expected overlap.
- Relevant queries rank the expected source first.
- Returned answers include source and chunk citations.
- A question with no corpus evidence abstains and returns no citations.
- Evaluation passes all labelled cases.

## Known gaps

The dataset is intentionally small. Lexical retrieval misses semantic matches. The score is not calibrated confidence, and sentence extraction is not semantic entailment verification. Passing these checks is evidence for this teaching baseline only, not production RAG quality.
