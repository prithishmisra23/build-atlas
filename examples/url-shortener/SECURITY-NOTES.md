# Security notes

This is an educational reference, not a hardened public URL service.

- The server accepts only absolute HTTP and HTTPS URLs.
- It does not fetch destinations, resolve previews, or follow redirects server-side.
- User input is stored with parameterised SQL statements.
- Short codes are generated using Python's cryptographic random generator.
- Add request rate limits, abuse detection, ownership/authentication, and operational monitoring before any public deployment.
- Review redirect abuse, phishing reports, data retention, and privacy requirements before launch.
