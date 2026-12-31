# Threat model

Protect the signing secret and compare signatures with a constant-time function. Reject stale timestamps and verify the exact raw body. Apply request-size limits before buffering. This example does not implement durable replay detection, key rotation, transport security, or event authorization; add these before production use.