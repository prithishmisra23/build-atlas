# Document Q&A: local retrieval and grounded answers

A runnable, dependency-free teaching implementation of a document Q&A pipeline. It demonstrates ingestion, overlapping chunking, lexical retrieval, source attribution, abstention and a tiny evaluation set.

**Important:** this is not an LLM-powered RAG product. It uses BM25-style lexical ranking and extracts a sentence from the best chunk. That deliberate constraint makes the retrieval and grounding mechanics inspectable and keeps the example reproducible without API keys or model downloads.

## Requirements

- Python 3.10+
- No third-party packages

## Run

From this directory:

```bash
python app.py list
python app.py search "Why does chunking use overlap?"
python app.py ask "What should a system do when evidence is missing?"
python app.py evaluate
python -m unittest -v
```

Expected evaluation: 5/5 cases. The dataset contains four answerable questions and one out-of-corpus question that must be rejected.

## Pipeline

1. Read Markdown files from `corpus/`.
2. Split text into overlapping chunks and retain source IDs.
3. Build an in-memory term-frequency index with inverse-document-frequency weights.
4. Rank chunks for a query.
5. Extract a sentence from the highest-ranked chunk and return its source citation.
6. Abstain when there is no lexical evidence or the top score is below the configured threshold.
7. Run a small evaluation set that checks expected source retrieval and correct abstention.

## Project structure

- `app.py`: ingestion, chunking, retrieval, answer selection, evaluation and CLI.
- `corpus/`: sample knowledge base.
- `evaluation/questions.json`: labelled retrieval and abstention cases.
- `test_app.py`: unit and evaluation tests.
- `THREAT-MODEL.md`: security boundaries and known risks.

## Limitations

- Lexical retrieval misses semantic matches and synonyms.
- The score is not a calibrated confidence probability.
- Sentence extraction is not a substitute for model-based synthesis.
- The evaluation set is intentionally small and is not evidence of production quality.
- The corpus is trusted local input; there is no upload endpoint, authentication or multi-tenant isolation.
- No persistence, vector database, embedding model or external LLM is included.

## Next extensions

1. Add PDF and HTML ingestion with explicit parser limits.
2. Add a dense embedding retriever behind a provider interface.
3. Add hybrid retrieval and reranking.
4. Add answer synthesis with strict source-grounding checks.
5. Expand evaluation with Recall@k, MRR, answer faithfulness and abstention precision/recall.
6. Add a web API only after authentication, upload validation, quotas and observability are designed.

See `THREAT-MODEL.md` before adapting this example.
