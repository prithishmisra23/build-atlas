# Security Model

Build Atlas contains educational specifications and reference implementations. Some exercises intentionally discuss failure modes. This is not a security certification.

## Repository-wide rules
- Never commit secrets, private keys, tokens, or real personal data.
- Use synthetic data in examples and failure labs.
- Mark intentionally vulnerable examples clearly and isolate them.
- Do not run destructive exercises against production systems.
- Attribute external code, diagrams, and datasets and check their licences.

## Reference implementation expectations
- Validate untrusted input at system boundaries.
- Use parameterised database operations.
- Document authentication and authorisation assumptions.
- Explain network exposure and deployment risks.
- Prefer safe defaults and least privilege.
- Record known limitations prominently.

## Reporting
Use GitHub's private vulnerability reporting for security issues affecting maintained code. Do not publish exploit details before maintainers can investigate.
