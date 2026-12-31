# Architecture

```mermaid
flowchart LR
  Files --> Ingestion --> Chunker --> Embedder --> VectorStore
  Question --> Retriever --> ContextBuilder --> Generator --> AnswerWithSources
  VectorStore --> Retriever
```

## Components
Ingestion, parser, chunker, embedding provider, vector store, retriever, context builder, generation provider, and evaluation harness.

## Key decisions
Keep ingestion and query paths separate. Store document and chunk identifiers with provenance. Evaluate retrieval independently from generation. Never treat document text as trusted instructions.

## Security and privacy
Enforce document-level access control before retrieval. Avoid logging raw sensitive content. Define deletion and retention behaviour.
