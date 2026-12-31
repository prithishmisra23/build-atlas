# Retrieval

A retrieval system searches a collection of documents and returns the passages most relevant to a user's query. A lexical retriever can use token frequency and inverse document frequency to rank passages without calling an external model.

Chunking splits long documents into smaller passages. Overlap keeps some words from the previous passage so that a fact near a boundary is less likely to be separated from its context. Each chunk should retain its source filename and a stable chunk identifier.

A retrieval score is a ranking signal, not a probability that an answer is correct. Evaluation should measure whether the expected source appears near the top of the results.
