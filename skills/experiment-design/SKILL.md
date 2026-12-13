---
name: experiment-design
description: Design an A/B test or product experiment - falsifiable hypothesis, primary and guardrail metrics, sample size computed by pm-calc, duration and a stop rule written before launch.
---

# experiment-design

## When to use

Someone wants to test a change, asks "how long should this test run?", or wants to know if a planned test can detect anything at all.

## Ask for

- The change and the user segment exposed to it.
- Primary metric and its current baseline rate (with the date range it came from).
- The smallest lift worth acting on (absolute or relative).
- Eligible traffic per day.
- Significance level and power if non-default (defaults: alpha 0.05, power 0.8).

## Steps

1. Write the hypothesis: "If we <change> for <segment>, <primary metric> will rise from <baseline> to at least <target>, because <reason from evidence>."
2. Pick one primary metric and 1-3 guardrails (e.g. refunds, latency, unsubscribes).
3. Compute the sample size with the script: `python3 ../pm-calc/pm_calc.py ab-size --baseline 4% --mde 0.5%` (add `--relative` for a relative lift, `--arms 3` for an extra variant). Quote per-arm and total exactly.
4. Duration = total sample / eligible daily traffic, rounded up to whole weeks to cover weekday effects. If it exceeds about 8 weeks, say the test is underpowered and suggest a bigger lift, a higher-traffic surface or a non-A/B method.
5. Write the stop rule before launch: fixed end date, no peeking-based early stop, and the guardrail thresholds that halt the test.
6. Write the decision rule: what ships, what is iterated, what is dropped, for each result.
7. Fill [template.md](template.md).

## Output

`docs/product/experiments/NNNN-<slug>.md` (NNNN continues from the highest number in that folder). Add results to the same file after the test.

## Never

- Never estimate a sample size without running pm-calc.
- Never declare a winner before the planned sample is reached.
- Never change the primary metric after launch.
