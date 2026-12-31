#!/usr/bin/env python3
"""Structural validator for Build Atlas blueprint folders."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "blueprint.yaml", "problem.md", "product-spec.md", "architecture.md",
    "implementation.md", "verification.md", "failure-lab.md",
    "extensions.md", "ship-checklist.md",
]
KEYS = ["id:", "title:", "summary:", "difficulty:", "topics:",
        "estimated_hours:", "prerequisites:", "deliverables:", "verification:"]

def validate(folder: Path) -> list[str]:
    errors = []
    for name in REQUIRED:
        if not (folder / name).is_file():
            errors.append(f"{folder.name}: missing {name}")
    meta = folder / "blueprint.yaml"
    if meta.exists():
        content = meta.read_text(encoding="utf-8")
        for key in KEYS:
            if key not in content:
                errors.append(f"{folder.name}: blueprint.yaml missing {key}")
    for name in ("verification.md", "failure-lab.md"):
        path = folder / name
        if path.exists() and len(path.read_text(encoding="utf-8").strip()) < 80:
            errors.append(f"{folder.name}: {name} needs substantive content")
    return errors

def main() -> int:
    try:
        json.loads((ROOT / "schema/blueprint.schema.json").read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"Invalid JSON schema: {exc}")
        return 1
    folders = sorted(p for p in (ROOT / "blueprints").iterdir() if p.is_dir())
    if not folders:
        print("No blueprint folders found.")
        return 1
    errors = [e for folder in folders for e in validate(folder)]
    if errors:
        print("\n".join(f"ERROR: {e}" for e in errors))
        return 1
    print(f"OK: {len(folders)} blueprint folders passed structural checks.")
    print("Note: this does not execute or verify project implementations.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
