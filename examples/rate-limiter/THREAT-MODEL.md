# Threat Model

## Assets
- Availability of the protected service.
- Integrity of rate-limit decisions.
- Privacy of client identifiers and request metadata.

## Trust boundaries
- The HTTP caller supplies a key; it is untrusted input.
- SQLite is a local persistence boundary.
- The demo has no authentication or trusted proxy integration.

## Risks and mitigations
- Key spoofing: callers can rotate arbitrary keys. Production must derive identity from authenticated principals or a trusted edge.
- Storage exhaustion: event rows grow with traffic. Add bounded retention, partitioning or a datastore with expiry.
- Local database contention: SQLite serialises writers. Use a shared rate-limit service for multi-node deployments.
- Clock changes: wall-clock adjustments can affect windows. Production designs should define clock source and skew handling.
- Denial of service: this demo has no global limits, request quotas or upstream protection.

Do not expose this demo publicly as a security boundary.
