# Architecture

```mermaid
flowchart TD
    A[Markdown corpus] --> B[Loader]
    B --> C[Overlapping chunker]
    C --> D[Chunk records with source IDs]
    D --> E[BM25-style lexical index]
    Q[User question] --> R[Query tokenizer]
    R --> E
    E --> S[Ranked chunks]
    S --> T{Evidence above threshold?}
    T -->|No| U[Abstain]
    T -->|Yes| V[Extract supported sentence]
    V --> W[Answer plus source citation]
```

The index is built in memory at process startup. The implementation is deterministic and has no external model or service dependency. Search scores rank documents; they are not probabilities.
