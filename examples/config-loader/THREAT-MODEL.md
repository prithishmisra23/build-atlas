# Threat model

Configuration affects application behaviour and may contain secrets in real deployments. This example supports only non-secret settings. Restrict file permissions, keep credentials in a secret manager, validate at startup, and avoid logging complete configuration objects.