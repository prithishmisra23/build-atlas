# Product specification

## User stories
- An operator can ingest supported documents.
- A user can ask a question over the indexed corpus.
- Answers include stable source references.
- The system signals when evidence is insufficient.

## Functional requirements
Document parsing, chunking, embedding, indexing, retrieval, answer generation, citations, and deletion/re-indexing.

## Non-functional requirements
Access control, source traceability, bounded context, cost visibility, and retention controls.

## Acceptance criteria
- Every factual answer points to retrieved chunks.
- No-result queries produce abstention or clarification.
- Deleting a document removes its chunks from retrieval.
- Access filters are applied before content reaches the model.
