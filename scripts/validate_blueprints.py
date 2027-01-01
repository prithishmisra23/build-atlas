#!/usr/bin/env python3
"""Structural and metadata validator for Build Atlas blueprint folders."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from atlas.catalogue import parse_metadata

REQUIRED = [
    "blueprint.yaml", "problem.md", "product-spec.md", "architecture.md",
    "implementation.md", "verification.md", "failure-lab.md",
    "extensions.md", "ship-checklist.md",
]
VALID_DIFFICULTIES = {"beginner", "intermediate", "advanced"}

def validate(folder: Path) -> list[str]:
    errors = []
    for name in REQUIRED:
        path = folder / name
        if not path.is_file():
            errors.append(f"{folder.name}: missing {name}")
        elif path.stat().st_size == 0:
            errors.append(f"{folder.name}: {name} is empty")
    meta = folder / "blueprint.yaml"
    if meta.is_file():
        try:
            data = parse_metadata(meta)
            if data["id"] != folder.name:
                errors.append(f"{folder.name}: id must match directory name")
            if data["difficulty"] not in VALID_DIFFICULTIES:
                errors.append(f"{folder.name}: invalid difficulty {data['difficulty']!r}")
            if data["estimated_hours"] < 1:
                errors.append(f"{folder.name}: estimated_hours must be positive")
            for key in ("topics", "prerequisites", "deliverables", "verification"):
                if not data[key] or any(not item for item in data[key]):
                    errors.append(f"{folder.name}: {key} must contain non-empty items")
            if data["status"] not in {"specification", "reference-implementation"}:
                errors.append(f"{folder.name}: invalid status")
        except (OSError, ValueError, KeyError) as exc:
            errors.append(f"{folder.name}: invalid blueprint metadata: {exc}")
    for name in ("verification.md", "failure-lab.md"):
        path = folder / name
        if path.is_file() and len(path.read_text(encoding="utf-8").strip()) < 80:
            errors.append(f"{folder.name}: {name} needs substantive content")
    return errors

def main() -> int:
    folders = sorted(p for p in (ROOT / "blueprints").iterdir() if p.is_dir())
    if not folders:
        print("No blueprint folders found.")
        return 1
    errors = [error for folder in folders for error in validate(folder)]
    if errors:
        print("\\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"OK: {len(folders)} blueprint folders passed structural and metadata checks.")
    print("Note: this does not execute or verify project implementations.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
