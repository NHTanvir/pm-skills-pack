---
name: launch-checklist
description: Produce a launch readiness checklist tailored to the release size - owners, go/no-go criteria, rollout and rollback plan, support and comms - so nothing ships half-ready.
---

# launch-checklist

## When to use

A feature or product is close to release and the team needs to confirm it is ready, or plan a staged rollout.

## Ask for

- What is launching (PRD link) and the launch date.
- Launch size: tier 1 (major, external announcement), tier 2 (notable feature), tier 3 (small or silent).
- Rollout method: feature flag, percentage rollout, beta group, or all at once.
- Owners for engineering, support, marketing, sales and docs.

## Steps

1. Pick checklist sections by tier: tier 3 needs Quality, Rollout and Support; tier 2 adds Docs and Internal comms; tier 1 adds External comms, Sales enablement and Legal/compliance.
2. For each item, name one owner and a due date. Items with no owner are blockers.
3. Write go/no-go criteria that are checkable: open bug counts by severity, metrics dashboards live, support trained, rollback tested.
4. Write the rollout plan in stages with the metric and threshold that allows the next stage.
5. Write the rollback plan: trigger, who decides, steps, and how users are told.
6. Add the success metrics to watch for the first two weeks and who reviews them.
7. Fill [template.md](template.md).

## Output

`docs/product/launches/<slug>.md`

## Never

- Never mark an item done without its owner confirming it.
- Never skip the rollback plan, even for tier 3.
- Never set a launch date the user did not give.
