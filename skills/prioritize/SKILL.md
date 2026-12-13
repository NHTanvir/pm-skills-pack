---
name: prioritize
description: Rank a backlog with RICE, ICE or WSJF computed by the pm-calc script, then explain the ranking and the judgement calls. Use for "what should we build next?".
---

# prioritize

## When to use

There are more candidate items than capacity and the team wants a ranked, defensible order.

## Ask for

- The backlog as a CSV or JSON file, or a list you will convert to `backlog.csv`.
- The model: RICE (default, reach-based products), ICE (quick early-stage triage) or WSJF (delivery teams with cost-of-delay estimates).
- Inputs per item. RICE: `id,title,reach,impact,confidence,effort`. ICE: `id,title,impact,confidence,ease`. WSJF: `id,title,cost_of_delay,job_size`.
- The time period reach is counted over, and who estimated effort.

## Steps

1. Build or check the CSV. Ask for every missing value in one message; never fill gaps yourself.
2. Run the calculator from this skill's folder: `python3 ../pm-calc/pm_calc.py rice backlog.csv` (or `ice` / `wsjf`). Use `--json` if you need to reason over the rows.
3. If it exits with code 2, show the listed problems to the user and stop until they are fixed.
4. Paste the table exactly as printed. Do not reorder it by hand.
5. Below the table, write: top three items and why they lead, items whose rank depends on a low-confidence estimate, ties, and dependencies that force a different build order.
6. If the user overrides the order, record the override and reason; suggest a decision-log entry for big ones.
7. Fill [template.md](template.md).

## Output

`docs/product/prioritization/<YYYY-MM-DD>-<slug>.md`, with the input CSV saved next to it as `<YYYY-MM-DD>-<slug>.csv`.

## Never

- Never compute scores in prose or adjust the script's numbers.
- Never invent reach, impact, confidence or effort.
- Never hide a manual override; it goes in the doc with a reason.
