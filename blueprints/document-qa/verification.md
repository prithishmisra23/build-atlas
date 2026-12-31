# Verification

- Ingest a known document and retrieve a phrase from it.
- Ask a question with a known answer and verify source references.
- Ask a question absent from the corpus and verify abstention.
- Delete a document and verify its chunks are no longer retrievable.
- Test access isolation between two users or tenants.
- Track retrieval metrics such as recall@k on a small labelled dataset.

Record model, embedding model, chunk size, overlap, and retrieval parameters. This is a specification-only blueprint; no runnable RAG implementation is included yet.
