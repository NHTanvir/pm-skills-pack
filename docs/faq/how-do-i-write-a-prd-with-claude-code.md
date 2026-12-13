# How do I write a PRD with Claude Code?

Install the pack, then ask in plain words:

```text
use prd-writer for team-level CSV export
```

The `prd-writer` skill asks for the problem, users, must-haves, non-goals and constraints, then writes `docs/product/prd/0001-team-level-csv-export.md`. Numbering continues from the highest file in that folder.

Every requirement gets an ID (`R1`, `R2`...) and a Must / Should / Could priority. Anything you did not provide, such as a metric target, is written as `TBD` and listed under Open questions instead of being made up.

Next step: `use user-stories on docs/product/prd/0001-team-level-csv-export.md`. Each story lands in `docs/product/stories/` with Given/When/Then acceptance criteria that a coding agent can turn into tests.

If there is no problem statement yet, start with the `problem-statement` skill. The PRD links to it.
