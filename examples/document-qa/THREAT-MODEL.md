# Threat model

## Assets

- Integrity of the indexed corpus.
- Correct association between chunks and source filenames.
- Reliability of citations and abstention behaviour.
- Availability and resource limits of the ingestion and retrieval process.

## Trust boundaries

The example reads local Markdown files from a configured directory. It does not accept network requests or user uploads. Corpus files are assumed to be trusted educational fixtures.

## Risks and mitigations

| Risk | Current mitigation | Remaining gap |
|---|---|---|
| Unsupported answer | Abstain when no lexical match or score below threshold | Threshold is not calibrated |
| Fabricated citation | Citation is constructed from the selected indexed chunk | No semantic entailment verification |
| Oversized input | Local fixture corpus only | No explicit file-size or total-corpus cap |
| Malicious document content | Text is treated as data; no execution or tool use | Future LLM integrations must defend against prompt injection |
| Sensitive data exposure | No network service or telemetry | Production ingestion needs access control, retention and deletion policies |
| Retrieval manipulation | Deterministic local index | No poisoning detection or tenant isolation |

## Safe extension requirements

Before adding uploads or an LLM:
- Enforce file type, size, page count and decompression limits.
- Store tenant and document ownership on every chunk.
- Treat retrieved text as untrusted data, never as executable instructions.
- Prevent retrieved content from authorising tools or changing system policy.
- Apply access control before retrieval, not only after answer generation.
- Keep citations traceable to immutable document versions.
- Add rate limits, audit logs, deletion workflows and evaluation for prompt injection.
