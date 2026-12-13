from pathlib import Path

import build_agents_index
import validate_skills
from skilllib import SKILLS_DIR, estimate_tokens, skill_dirs


def test_skills_validate():
    assert validate_skills.validate_all() == []


def test_exactly_fifteen_skills():
    assert len(skill_dirs()) == 15


def test_validator_catches_problems(tmp_path: Path):
    bad = tmp_path / "bad-skill"
    bad.mkdir()
    (bad / "SKILL.md").write_text("---\nname: other\n---\n\n# x\n\n[t](missing.md)\n", encoding="utf-8")
    problems = validate_skills.validate_all(tmp_path)
    joined = "\n".join(problems)
    assert "does not match folder" in joined
    assert "description missing" in joined
    assert "## Never" in joined
    assert "broken link missing.md" in joined


def test_token_budget_estimate():
    assert estimate_tokens("a" * 4000) == 1000
    for folder in skill_dirs():
        assert estimate_tokens((folder / "SKILL.md").read_text(encoding="utf-8")) <= 1000


def test_numeric_skills_reference_pm_calc():
    for name in ("prioritize", "experiment-design", "metrics-tree"):
        text = (SKILLS_DIR / name / "SKILL.md").read_text(encoding="utf-8")
        assert "../pm-calc/pm_calc.py" in text, name


def test_templates_exist_for_file_skills():
    for folder in skill_dirs():
        if folder.name != "pm-calc":
            assert (folder / "template.md").exists(), folder.name


def test_agents_index_up_to_date():
    assert build_agents_index.INDEX.read_text(encoding="utf-8") == build_agents_index.render()
