# Architecture

```mermaid
flowchart LR
 Client --> API --> LinkService
 LinkService --> SQL[(Relational DB)]
 LinkService -. optional .-> Cache[(Cache)]
```

Use a unique database constraint on `code`; do not rely on randomness alone. Add caching only after measuring lookup pressure. Avoid server-side URL preview fetching in the baseline to prevent SSRF.

## Security and operational considerations
Document trust boundaries, failure modes, and observability before deployment.
