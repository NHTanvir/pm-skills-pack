# How do I calculate a RICE score?

RICE = reach x impact x confidence / effort.

- Reach: people or events affected in a fixed period (say, per quarter).
- Impact: 0.25 (minimal), 0.5, 1, 2, 3 (massive).
- Confidence: `50%`, `80%`, `100%` (or `0.5`, `0.8`, `1`).
- Effort: person-months, above zero.

Put your backlog in a CSV:

```csv
id,title,reach,impact,confidence,effort
A,Saved searches,2000,1,80%,2
B,Bulk export,500,2,0.5,1
```

Run the calculator (Python 3.11+, no installs):

```bash
python3 skills/pm-calc/pm_calc.py rice backlog.csv
```

It prints a ranked Markdown table. Ties keep their input order. Add `--json` for machine-readable output. If a value is missing or invalid, it lists every problem at once and exits with code 2.

Inside an agent, ask `use prioritize on backlog.csv`. The skill runs the same script and writes the table plus the reasoning to `docs/product/prioritization/`. ICE and WSJF work the same way: `pm_calc.py ice` and `pm_calc.py wsjf`.
