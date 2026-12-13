# pm-skills-pack vs deanpeters/Product-Manager-Skills

Both are Markdown skill packs for AI agents that do product management work. They aim at different needs.

| | pm-skills-pack | deanpeters/Product-Manager-Skills |
|---|---|---|
| Licence | MIT | CC BY-NC-SA 4.0 (non-commercial, share-alike) |
| Skills | 15 core skills | 97 skills plus 6 command workflows |
| Scope | Discovery to release notes | Much broader, including career coaching and teaching material |
| Numbers | Every score, sample size and SaaS metric comes from `pm_calc.py` | 2 of 97 skills ship a script; most math is done in prose |
| Output | Fixed paths under `docs/product/` in your repo | Varies by skill |
| Install | `npx skills add`, Claude Code plugin, or `dist/AGENTS.md` | ZIPs, Claude Code plugin bundles, a Codex pack |
| Tests | CI validates skills and runs calculator tests on three OSes | Release build workflow; no test workflow on pull requests |

## Choose Product-Manager-Skills when

- You want depth: many frameworks, coaching skills and teaching material.
- Your use is non-commercial, or your legal team has cleared the licence.

## Choose pm-skills-pack when

- You need a licence that allows work and product use.
- You want numbers computed by code, with LTV refused when churn is unknown.
- You want PM documents next to the code, with acceptance criteria a coding agent can build tests from.
- You prefer a small pack you can read in an hour.

No text in this repo was copied from Product-Manager-Skills.
