# Problem

Developers need to answer questions from a bounded document collection while preserving the origin of every answer. A useful baseline must retrieve relevant passages, identify their source, and refuse questions for which the corpus provides no evidence.

This blueprint starts with a local Markdown corpus and a deterministic lexical retriever. It isolates the retrieval and grounding mechanics before introducing embeddings or a generative model.

## Constraints

- Python 3.10+ and the standard library only.
- Local synthetic documents; no network service or external model.
- The retrieval score is a ranking signal, not calibrated confidence.
- The baseline extracts a sentence; it does not generate new facts.

## Success metric

The labelled evaluation set retrieves the expected source for supported questions and abstains on an out-of-corpus question.
