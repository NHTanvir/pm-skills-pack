"""Shared helpers for reading skill folders."""

from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
REQUIRED_SECTIONS = ["When to use", "Ask for", "Steps", "Output", "Never"]
MAX_TOKENS = 1000
MAX_SKILLS = 15


def estimate_tokens(text: str) -> int:
    """Rough token count: one token per four characters."""
    return math.ceil(len(text) / 4)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Read simple `key: value` YAML frontmatter between --- lines."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}
    fields = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def skill_dirs(skills_dir: Path = SKILLS_DIR) -> list[Path]:
    return sorted(p for p in skills_dir.iterdir() if p.is_dir())
