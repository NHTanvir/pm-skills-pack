---
name: metrics-tree
description: Define a north star metric and the input metrics that drive it, each with an exact formula, data source and owner, plus guardrails against gaming.
---

# metrics-tree

## When to use

A team lacks a shared definition of success, has too many dashboards, or is about to set goals.

## Ask for

- What the product does for customers, in one sentence.
- The business model (subscription, transactional, ads, usage-based).
- Metrics already tracked and where the data lives.
- Known definitional disputes ("what counts as active?").

## Steps

1. Propose a north star that measures value delivered to customers and leads revenue. Give two alternatives and say why the chosen one wins.
2. Break it into 3-5 input metrics the team can move directly (breadth, depth, frequency, efficiency). Each must add up to or clearly cause the north star.
3. For every metric write: exact formula, time window, segment filters, data source (table or event name the user gave), owner, and current value or "not measured".
4. Add 1-3 guardrail metrics that would catch harmful gaming (churn, support load, latency, refunds).
5. Flag metrics that need new instrumentation as tasks.
6. For SaaS revenue metrics (LTV, payback), point to `../pm-calc/pm_calc.py saas` rather than computing them here.
7. Fill [template.md](template.md).

## Output

`docs/product/metrics/metrics-tree.md`

## Never

- Never use a vanity metric (sign-ups, page views) as the north star.
- Never leave a metric without a formula and a time window.
- Never state a current value the user did not provide.
