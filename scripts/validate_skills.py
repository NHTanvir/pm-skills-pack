#!/usr/bin/env python3
"""Check every skill: frontmatter, name matches folder, token budget, sections, output path, links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from skilllib import (
    MAX_SKILLS,
    MAX_TOKENS,
    REQUIRED_SECTIONS,
    SKILLS_DIR,
    estimate_tokens,
    parse_frontmatter,
    skill_dirs,
)

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def validate_skill(folder: Path) -> list[str]:
    """Return a list of problems for one skill folder."""
    problems: list[str] = []
    skill_file = folder / "SKILL.md"
    if not skill_file.exists():
        return [f"{folder.name}: SKILL.md missing"]
    text = skill_file.read_text(encoding="utf-8")
    meta = parse_frontmatter(text)
    if not meta:
        problems.append(f"{folder.name}: frontmatter missing")
    if meta.get("name") != folder.name:
        problems.append(f"{folder.name}: frontmatter name {meta.get('name')!r} does not match folder")
    if not meta.get("description"):
        problems.append(f"{folder.name}: description missing")
    tokens = estimate_tokens(text)
    if tokens > MAX_TOKENS:
        problems.append(f"{folder.name}: about {tokens} tokens, budget is {MAX_TOKENS}")
    headings = re.findall(r"^## (.+)$", text, re.MULTILINE)
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            problems.append(f"{folder.name}: section '## {section}' missing")
    output = text.split("## Output", 1)[1].split("\n## ", 1)[0] if "## Output" in text else ""
    if output and "docs/product/" not in output and "stdout" not in output:
        problems.append(f"{folder.name}: Output section names no docs/product/ path or stdout")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "#", "<")):
            continue
        if not (folder / target.split("#")[0]).exists():
            problems.append(f"{folder.name}: broken link {target}")
    return problems


def validate_all(skills_dir: Path = SKILLS_DIR) -> list[str]:
    folders = skill_dirs(skills_dir)
    problems = [p for folder in folders for p in validate_skill(folder)]
    if len(folders) > MAX_SKILLS:
        problems.append(f"{len(folders)} skills found, the v0.1 limit is {MAX_SKILLS}")
    return problems


def main() -> int:
    problems = validate_all()
    for problem in problems:
        print(problem, file=sys.stderr)
    if not problems:
        print(f"{len(skill_dirs())} skills valid")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
