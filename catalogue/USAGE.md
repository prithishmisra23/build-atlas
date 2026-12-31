# Catalogue tooling

Regenerate the Markdown index:

```bash
python -m atlas.cli catalogue --format markdown --output catalogue/README.md
```

Generate machine-readable JSON:

```bash
python -m atlas.cli catalogue --format json --output catalogue/catalogue.json
```

The parser supports the deliberately small YAML subset used by Build Atlas metadata and fails on unknown fields or unsupported structures. The JSON Schema contract is in `schema/blueprint.schema.json`.
