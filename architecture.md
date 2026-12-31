# Architecture

```mermaid
flowchart TD
  Files[Markdown corpus] --> Loader
  Loader --> Chunker[Overlapping chunker]
  Chunker --> Records[Text chunks + source IDs]
  Records --> Index[BM25-style lexical index]
  Question --> Tokenizer
  Tokenizer --> Index
  Index --> Ranked[Ranked passages]
  Ranked --> Gate{Evidence above threshold?}
  Gate -->|No| Abstain[Abstain]
  Gate -->|Yes| Extract[Extract supported sentence]
  Extract --> Answer[Answer + source citation]
```

## Components

- Loader: reads local Markdown fixtures.
- Chunker: splits documents into bounded overlapping passages.
- Index: builds term-frequency and inverse-document-frequency weights.
- Retriever: ranks passages for a query.
- Answer selector: extracts a sentence from the highest-ranked passage.
- Evaluation harness: checks expected sources and out-of-corpus abstention.

## Key decisions

Keep the baseline deterministic and dependency-free. Preserve source filenames and stable chunk identifiers. Treat ranking scores as ranking signals, not probabilities. Evaluate retrieval and abstention separately from any future answer-generation layer.

## Security and privacy

The current example reads trusted local fixtures only. Any future upload or LLM integration must add file limits, access control before retrieval, prompt-injection defences, retention/deletion rules and sensitive-data handling.
