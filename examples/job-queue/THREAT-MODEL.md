# Threat Model

## Assets
Job payload integrity, worker ownership, retry state and availability.

## Risks
- Untrusted payloads can contain sensitive data; production needs payload validation, access control and encryption.
- A worker can crash after an external side effect but before acknowledgement. Delivery is at-least-once; handlers need idempotency.
- Repeated failures can create load. Backoff is capped but production needs quotas, jitter and alerting.
- SQLite is a single-node store. Multi-node workers need a shared datastore and carefully designed atomic claim semantics.
- A worker identifier is not authentication. Production workers must authenticate and be authorised.

Do not use this demo as a public job broker.
