# URL Shortener Reference — Architecture Notes

## Request flow

```mermaid
sequenceDiagram
  participant C as Client
  participant H as HTTP Handler
  participant S as LinkStore
  participant D as SQLite
  C->>H: POST /api/links {url}
  H->>S: create(url)
  S->>S: Validate HTTP(S) destination
  S->>D: INSERT unique short code
  D-->>S: Stored mapping
  S-->>H: code
  H-->>C: 201 JSON short_url
  C->>H: GET /:code
  H->>S: resolve(code)
  S->>D: SELECT destination + increment clicks
  D-->>S: destination
  H-->>C: 302 Location: destination
```

## Persistence

SQLite stores a unique code, destination URL, creation timestamp, and click counter. The primary key is the collision boundary. The application retries code allocation a bounded number of times.

## Deliberate simplifications

- No accounts or ownership.
- No rate limiting or abuse-report workflow.
- No expiration or deletion.
- No background analytics aggregation.
- No custom domains or multi-region replication.
- No server-side URL fetching or preview generation.

## Extension exercises

1. Add a unique constraint-backed custom alias flow.
2. Add an expiry timestamp and test boundary conditions.
3. Add rate limiting and document the algorithm.
4. Add structured metrics without logging destination query strings.
