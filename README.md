# pm-skills-pack: product manager skills for Claude Code, Codex and any AI agent (MIT)

Fifteen MIT product-management skills — PRD to release notes — with calculators for every number and outputs your coding agent can build from.

```text
npx skills add NHTanvir/pm-skills-pack
# "use prd-writer for <feature>" → docs/product/prd/0001-<slug>.md
# "use prioritize on backlog.csv" → RICE table computed by pm_calc.py
```

## Why this pack

- **MIT licence.** Use it at work, fork it, embed it in products.
- **Numbers come from code.** `pm_calc.py` (Python standard library only) computes RICE, ICE, WSJF, A/B sample sizes and SaaS LTV, LTV:CAC and CAC payback. Skills call it instead of doing math in prose. LTV is refused when churn is unknown.
- **Fifteen skills, no navigator.** Each skill is under 1,000 tokens. The table below is the whole map.
- **Output lands in your repo.** Fixed paths under `docs/product/`. Stories carry Given/When/Then acceptance criteria a coding agent can turn into tests.
- **Tested on every pull request.** CI validates every skill (frontmatter, token budget, sections, links) and runs the calculator tests on Linux, macOS and Windows.

## Which skill do I need?

| I need to... | Skill | Writes to |
|---|---|---|
| Get a score, sample size, LTV or payback | `pm-calc` | stdout |
| Pin down who has the problem and the evidence | `problem-statement` | `docs/product/problems/NNNN-<slug>.md` |
| Prepare customer interviews | `discovery-interview-guide` | `docs/product/discovery/<slug>-guide.md` |
| Map an outcome to opportunities and experiments | `opportunity-tree` | `docs/product/discovery/opportunity-tree-<slug>.md` |
| Write a PRD | `prd-writer` | `docs/product/prd/NNNN-<slug>.md` |
| Split a PRD into testable stories | `user-stories` | `docs/product/stories/NNNN-<slug>.md` |
| Rank a backlog | `prioritize` | `docs/product/prioritization/<date>-<slug>.md` |
| Build a now/next/later roadmap | `roadmap` | `docs/product/roadmap.md` |
| Define a north star and input metrics | `metrics-tree` | `docs/product/metrics/metrics-tree.md` |
| Design an A/B test | `experiment-design` | `docs/product/experiments/NNNN-<slug>.md` |
| Compare competitors with sources | `competitive-snapshot` | `docs/product/competitive/<date>-<slug>.md` |
| Send a weekly update | `stakeholder-update` | `docs/product/updates/<date>.md` |
| Get a launch ready | `launch-checklist` | `docs/product/launches/<slug>.md` |
| Write release notes | `release-notes` | `docs/product/releases/<version>.md` |
| Record a decision | `decision-log` | `docs/product/decisions/NNNN-<slug>.md` |

Every skill follows the same shape: When to use, Ask for, Steps, Output, Never. Each skill that writes a document ships its own `template.md`.

## Install

**Any agent that supports the skills CLI:**

```bash
npx skills add NHTanvir/pm-skills-pack
```

**Claude Code plugin:**

```text
/plugin marketplace add NHTanvir/pm-skills-pack
/plugin install pm-skills-pack@pm-skills-pack
```

**Manual (Claude Code):** copy the folders in `skills/` into `~/.claude/skills/` or your project's `.claude/skills/`. Keep them as siblings: numeric skills call `../pm-calc/pm_calc.py`.

**Codex CLI and other AGENTS.md agents:** clone the repo into your project (for example `vendor/pm-skills-pack`) and point your `AGENTS.md` at [`dist/AGENTS.md`](dist/AGENTS.md), which lists every skill and when to use it.

## Use the calculator directly

Python 3.11 or newer, nothing to install.

```bash
python3 skills/pm-calc/pm_calc.py rice backlog.csv          # ranked Markdown table
python3 skills/pm-calc/pm_calc.py wsjf backlog.csv --json   # JSON for agents
python3 skills/pm-calc/pm_calc.py ab-size --baseline 10% --mde 5%
python3 skills/pm-calc/pm_calc.py saas --arpa 100 --margin 80% --churn 2% --cac 1200
```

`backlog.csv` columns: `id,title,reach,impact,confidence,effort` for RICE, `id,title,impact,confidence,ease` for ICE, `id,title,cost_of_delay,job_size` for WSJF. JSON input (a list of objects) works too. Rates accept `5%` or `0.05`; `80` for a rate is rejected because it is ambiguous. Invalid input lists every problem at once and exits with code 2.

## FAQ

- [How do I write a PRD with Claude Code?](docs/faq/how-do-i-write-a-prd-with-claude-code.md)
- [How do I calculate a RICE score?](docs/faq/how-do-i-calculate-a-rice-score.md)
- [How big should my A/B test sample be?](docs/faq/how-big-should-my-ab-test-sample-be.md)
- [Can I use PM skill packs at work (license)?](docs/faq/can-i-use-pm-skill-packs-at-work.md)
- [How do I compute LTV when churn is unknown?](docs/faq/how-do-i-compute-ltv-when-churn-is-unknown.md)

## Compared with deanpeters/Product-Manager-Skills

Product-Manager-Skills is far broader: 97 skills plus command workflows, coaching skills and teaching material, under CC BY-NC-SA 4.0. This pack is smaller and narrower: 15 skills, MIT, calculator-backed, and writing into your repo. Use it when you need commercial-friendly PM workflows with correct numbers next to the code; use Product-Manager-Skills when you want its depth for non-commercial use. Details: [docs/vs-product-manager-skills.md](docs/vs-product-manager-skills.md).

No live-model evaluation of these skills has been run yet.

## Develop

```bash
uv sync --locked
uv run pytest -q
uv run ruff check . && uv run mypy
uv run python scripts/validate_skills.py
uv run python scripts/build_agents_index.py   # regenerate dist/AGENTS.md after editing a skill
npm ci && npm run lint:md
```

## Licence

[MIT](LICENSE)
