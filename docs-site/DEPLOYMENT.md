# Publish the documentation site

The static site is ready for GitHub Pages. The deployment workflow is intentionally manual because enabling Pages is a repository-level setting that requires an owner action.

## One-time repository setting

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Open the **Actions → Deploy Build Atlas docs** workflow.
4. Select **Run workflow** on the `main` branch.

The workflow uploads only the contents of `docs-site/`. After a successful run, the Pages environment URL appears in the workflow run and repository Pages settings. Re-run the workflow after later site changes.

## Local preview

```bash
python -m http.server 8080 --directory docs-site
```

Open http://127.0.0.1:8080. The site is static and has no runtime package installation, analytics, cookies or third-party JavaScript dependencies.
