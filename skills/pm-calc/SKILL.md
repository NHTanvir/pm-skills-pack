---
name: pm-calc
description: Compute product numbers with code instead of prose - RICE, ICE, WSJF backlog ranking, A/B test sample size, and SaaS LTV, LTV:CAC and CAC payback. Use whenever a PM answer contains a score, a sample size or a unit-economics figure.
---

# pm-calc

## When to use

Any time an answer needs a number: ranking a backlog, sizing an experiment, or checking SaaS unit economics. Never do this math in your head or in prose; run the script and quote its output.

## Ask for

- Backlog ranking: a CSV or JSON file with `id,title` plus the model's columns.
  - `rice`: `reach,impact,confidence,effort` (impact 0.25-3, confidence 0-100%, effort in person-months, above 0)
  - `ice`: `impact,confidence,ease` (impact and ease 1-10, confidence 0-100%)
  - `wsjf`: `cost_of_delay,job_size` (job size above 0)
- A/B size: baseline conversion rate and the smallest lift worth detecting.
- SaaS: monthly ARPA, gross margin, measured monthly churn, CAC.

## Steps

1. Find the script: `pm_calc.py` sits in this skill's folder. From a sibling skill use `../pm-calc/pm_calc.py`.
2. Run the matching subcommand. Add `--json` when you will process the result further.
   - `python3 pm_calc.py rice backlog.csv`
   - `python3 pm_calc.py wsjf backlog.json --json`
   - `python3 pm_calc.py ab-size --baseline 4% --mde 0.5%` (absolute lift; add `--relative` for "10% better")
   - `python3 pm_calc.py saas --arpa 120 --margin 78% --churn 2.5% --cac 900`
3. If it exits with code 2, show the user every listed problem and ask for the missing values in one message.
4. Quote numbers exactly as printed. State the formula once: RICE = reach x impact x confidence / effort; ICE = impact x confidence x ease; WSJF = cost of delay / job size; LTV = ARPA x margin / monthly churn; payback = CAC / (ARPA x margin).

Percentages are accepted as `5%` or `0.05`. A rate written as `80` is rejected on purpose, because it is ambiguous.

## Output

Prints to stdout: a ranked Markdown table, a sample-size summary, or a metrics table. The calling skill decides which file it goes into.

## Never

- Never compute LTV when churn is unknown or zero. The script refuses; do not work around it with a contract term, a guess, or an industry average.
- Never round, adjust or "sanity-correct" the script's numbers.
- Never invent inputs. A missing reach or effort is a question for the user.
