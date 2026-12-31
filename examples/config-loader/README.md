# Configuration Loader

Loads defaults, optional JSON configuration and environment overrides in this precedence order: defaults < JSON file < environment.

```bash
python -m unittest -v
```

Validates known keys, port range, host and log level. Environment variables use the APP_ prefix. No secrets, nested configuration or hot reload are supported.
