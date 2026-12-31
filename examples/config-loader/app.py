"""Load and validate JSON + environment application configuration."""
import json
from pathlib import Path
DEFAULTS={"host":"127.0.0.1","port":8000,"log_level":"INFO"}

def load_config(path=None,environ=None):
 import os
 env=os.environ if environ is None else environ
 config=dict(DEFAULTS)
 if path is not None:
  data=json.loads(Path(path).read_text(encoding="utf-8"))
  if not isinstance(data,dict): raise ValueError("config file must contain a JSON object")
  unknown=set(data)-set(DEFAULTS)
  if unknown: raise ValueError(f"unknown config keys: {', '.join(sorted(unknown))}")
  config.update(data)
 for key in DEFAULTS:
  env_key="APP_"+key.upper()
  if env_key in env: config[key]=env[env_key]
 try: config["port"]=int(config["port"])
 except (TypeError,ValueError) as exc: raise ValueError("port must be an integer") from exc
 if not 1<=config["port"]<=65535: raise ValueError("port must be between 1 and 65535")
 if not isinstance(config["host"],str) or not config["host"].strip(): raise ValueError("host must be non-empty")
 config["log_level"]=str(config["log_level"]).upper()
 if config["log_level"] not in {"DEBUG","INFO","WARNING","ERROR","CRITICAL"}: raise ValueError("unsupported log_level")
 return config
