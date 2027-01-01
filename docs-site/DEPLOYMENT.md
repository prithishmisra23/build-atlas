# Publish the documentation site

The static site is ready for GitHub Pages and is deployed by `.github/workflows/deploy-docs.yml` whenever `docs-site/**` changes on `main`.

## One-time repository setting

In the repository, open **Settings → Pages** and set **Build and deployment → Source** to **GitHub Actions**. The workflow then publishes the contents of `docs-site/`.

After the first successful deployment, the Pages environment URL appears on the workflow run and in the repository's Pages settings.

## Local preview

```bash
python -m http.server 8080 --directory docs-site
```

Open http://127.0.0.1:8080. The site is static and has no runtime package installation, analytics, cookies or third-party JavaScript dependencies.
