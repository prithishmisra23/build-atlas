"""Build Atlas CLI: initialise, inspect, validate, and catalogue blueprints."""
from __future__ import annotations
import argparse
import re
import shutil
import sys
from pathlib import Path

from atlas.catalogue import write_catalogue

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "blueprint-template"
REQUIRED = ("blueprint.yaml", "problem.md", "product-spec.md", "architecture.md", "implementation.md", "verification.md", "failure-lab.md", "extensions.md", "ship-checklist.md")
REQUIRED_KEYS = ("id:", "title:", "summary:", "difficulty:", "topics:", "estimated_hours:", "prerequisites:", "deliverables:", "verification:")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def validate(folder: Path) -> list[str]:
    errors: list[str] = []
    if not folder.is_dir():
        return [f"not a blueprint directory: {folder}"]
    for name in REQUIRED:
        path = folder / name
        if not path.is_file():
            errors.append(f"missing required file: {name}")
        elif path.stat().st_size == 0:
            errors.append(f"empty required file: {name}")
    meta = folder / "blueprint.yaml"
    if meta.is_file():
        content = meta.read_text(encoding="utf-8")
        for key in REQUIRED_KEYS:
            if not any(line.lstrip().startswith(key) for line in content.splitlines()):
                errors.append(f"blueprint.yaml missing field: {key[:-1]}")
        match = re.search(r"^id:\s*([a-z0-9-]+)\s*$", content, re.M)
        if match and not SLUG.fullmatch(match.group(1)):
            errors.append("id must be lowercase kebab-case")
        if match and match.group(1) != folder.name:
            errors.append(f"id '{match.group(1)}' does not match directory '{folder.name}'")
    return errors

def command_init(args: argparse.Namespace) -> int:
    if not SLUG.fullmatch(args.slug):
        print("Error: slug must use lowercase letters, numbers, and single hyphens.", file=sys.stderr)
        return 2
    destination = Path(args.output).resolve() / args.slug
    if destination.exists():
        print(f"Error: destination already exists: {destination}", file=sys.stderr)
        return 2
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE, destination)
    meta = destination / "blueprint.yaml"
    meta.write_text(meta.read_text(encoding="utf-8").replace("replace-with-project-slug", args.slug), encoding="utf-8")
    print(f"Created blueprint scaffold: {destination}")
    print("Next: edit blueprint.yaml and complete each required Markdown file.")
    return 0

def command_validate(args: argparse.Namespace) -> int:
    target = Path(args.path).resolve()
    folders = [target] if (target / "blueprint.yaml").exists() else sorted(p for p in target.iterdir() if p.is_dir()) if target.is_dir() else []
    if not folders:
        print(f"No blueprint folders found at {target}", file=sys.stderr)
        return 2
    failed = False
    for folder in folders:
        errors = validate(folder)
        if errors:
            failed = True
            for error in errors:
                print(f"FAIL {folder.name}: {error}")
        else:
            print(f"PASS {folder.name}")
    print(f"\n{len(folders)} blueprint(s) checked; {'issues found' if failed else 'structure looks good'}.")
    return 1 if failed else 0

def command_list(args: argparse.Namespace) -> int:
    root = Path(args.path).resolve()
    folders = sorted(p for p in root.iterdir() if p.is_dir() and (p / "blueprint.yaml").exists()) if root.is_dir() else []
    if not folders:
        print("No blueprints found.")
        return 0
    for folder in folders:
        meta = (folder / "blueprint.yaml").read_text(encoding="utf-8")
        title = next((line.split(":", 1)[1].strip() for line in meta.splitlines() if line.startswith("title:")), folder.name)
        level = next((line.split(":", 1)[1].strip() for line in meta.splitlines() if line.startswith("difficulty:")), "unspecified")
        print(f"{folder.name:24} [{level}] {title}")
    return 0

def command_catalogue(args: argparse.Namespace) -> int:
    try:
        write_catalogue(Path(args.path).resolve(), Path(args.output).resolve(), args.format)
    except (OSError, ValueError) as exc:
        print(f"Catalogue generation failed: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {args.format} catalogue to {Path(args.output).resolve()}")
    return 0

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="atlas", description="Build Atlas blueprint toolkit")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init", help="create a new blueprint scaffold")
    init.add_argument("slug")
    init.add_argument("--output", default="blueprints")
    init.set_defaults(func=command_init)
    check = sub.add_parser("validate", help="validate one blueprint or a directory of blueprints")
    check.add_argument("path", nargs="?", default="blueprints")
    check.set_defaults(func=command_validate)
    listing = sub.add_parser("list", help="list available blueprints")
    listing.add_argument("path", nargs="?", default="blueprints")
    listing.set_defaults(func=command_list)
    catalogue = sub.add_parser("catalogue", help="generate a JSON or Markdown catalogue from metadata")
    catalogue.add_argument("--path", default="blueprints")
    catalogue.add_argument("--format", choices=("json", "markdown"), default="markdown")
    catalogue.add_argument("--output", default="catalogue/README.md")
    catalogue.set_defaults(func=command_catalogue)
    args = parser.parse_args(argv)
    return args.func(args)

if __name__ == "__main__":
    raise SystemExit(main())
