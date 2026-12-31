# Threat model

Treat logs as untrusted input. The parser counts malformed records and does not execute content. Production tooling should stream large files with explicit size limits, redact credentials and personal data before storage, and avoid rendering attacker-controlled strings as HTML.