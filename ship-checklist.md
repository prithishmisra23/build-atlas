# Ship checklist

For the current local teaching baseline:

- [x] Local corpus ingestion is deterministic.
- [x] Chunks retain source and chunk identifiers.
- [x] Answers expose the selected source citation.
- [x] Unsupported questions can abstain without citations.
- [x] Unit tests and a labelled evaluation set are included.
- [x] Limitations are documented.

Before turning this into a networked or production service:

- [ ] Enforce document access control before retrieval.
- [ ] Add upload type, size, page and decompression limits.
- [ ] Treat retrieved content as untrusted data, not executable instructions.
- [ ] Implement deletion, retention and audit policies.
- [ ] Exclude sensitive content from logs.
- [ ] Add a larger evaluation benchmark and calibrated thresholds.
- [ ] Add observability, quotas, authentication and abuse controls.
