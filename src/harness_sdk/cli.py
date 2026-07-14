"""Project generator for the Harness Engineering golden path."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

CASE_TYPES = ("agent", "rag-document", "data-migration")


def create_case(name: str, case_type: str, destination: Path, force: bool = False) -> Path:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError("case name must contain letters or numbers")
    target = destination / slug
    if target.exists() and not force:
        raise FileExistsError(f"{target} already exists; use --force to replace")
    if target.exists():
        shutil.rmtree(target)
    packaged_templates = Path(__file__).resolve().parent / "templates"
    repository_templates = Path(__file__).resolve().parents[2] / "templates"
    template_root = packaged_templates if packaged_templates.exists() else repository_templates
    target.mkdir(parents=True)
    shutil.copy(template_root / "project-intake.md", target / "project-intake.md")
    shutil.copy(template_root / "adr.md", target / "ADR-001.md")
    shutil.copy(template_root / "release-manifest.yaml", target / "release-manifest.yaml")
    shutil.copy(template_root / "cases" / f"{case_type}.yaml", target / "case.yaml")
    (target / "evals").mkdir()
    (target / "runbooks").mkdir()
    (target / "README.md").write_text(
        f"# {name}\n\nCase type: `{case_type}`\n\nStart with `project-intake.md`.\n",
        encoding="utf-8",
    )
    return target


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="harness")
    commands = root.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="create a new case from the golden path")
    new.add_argument("name")
    new.add_argument("--type", choices=CASE_TYPES, required=True)
    new.add_argument("--destination", type=Path, default=Path.cwd())
    new.add_argument("--force", action="store_true")
    return root


def main() -> None:
    args = parser().parse_args()
    if args.command == "new":
        print(create_case(args.name, args.type, args.destination, args.force))
