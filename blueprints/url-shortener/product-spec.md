# Product specification

## User stories
- A user submits a valid URL and receives a short code.
- A visitor opens the short URL and is redirected.
- An owner views basic click counts.

## Requirements
- Generate collision-safe short codes.
- Validate URL schemes; allow only HTTP and HTTPS.
- Support optional expiry.
- Unknown codes return 404.

## Out of scope
Custom domains, advanced fraud detection, and multi-region deployment.
