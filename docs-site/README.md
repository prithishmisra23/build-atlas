# Build Atlas documentation site

A dependency-free static catalogue frontend. It can be hosted by GitHub Pages, Cloudflare Pages, Netlify or any static file server.

## Local preview

From the repository root:

```bash
python -m http.server 8080 --directory docs-site
```

Open http://127.0.0.1:8080.

The site links directly to canonical blueprint and implementation folders in GitHub. Project search runs client-side; no analytics, cookies, backend or third-party JavaScript is required.
