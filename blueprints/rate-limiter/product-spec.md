# Product specification

## User stories
- As an API developer, I can check whether a client key may proceed.
- As a client, I receive an HTTP 429 response when over quota.
- As an operator, I can configure the maximum count and window duration.

## Acceptance criteria
- POST /check accepts a JSON object with a non-empty key of at most 128 characters.
- Valid requests return 200 when allowed and 429 when denied.
- Invalid JSON, missing keys and oversized bodies return a 4xx response.
- The response includes allowed, limit, remaining and retry_after.
- Each key is evaluated independently.

## Out of scope
Authentication, distributed coordination, policy tiers, dashboards and production deployment.
