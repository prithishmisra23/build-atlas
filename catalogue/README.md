# Generated catalogue

Run `python -m atlas.cli catalogue --format markdown --output catalogue/README.md` to regenerate this index from the metadata in `blueprints/*/blueprint.yaml`.

The generated JSON form is useful for static-site search, filters and downstream tooling:

```bash
python -m atlas.cli catalogue --format json --output catalogue/catalogue.json
```

The metadata parser supports the deliberately small YAML subset used in this repository and fails on unknown fields or unsupported structures. The full schema contract is in `schema/blueprint.schema.json`.
