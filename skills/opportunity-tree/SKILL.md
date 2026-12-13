---
name: opportunity-tree
description: Map a desired outcome to customer opportunities, candidate solutions and the cheapest experiments that test them, as a Markdown tree a team can review.
---

# opportunity-tree

## When to use

The team has an outcome to move and many ideas, and needs to see which customer needs the ideas serve and what to test first.

## Ask for

- One measurable outcome (e.g. "raise week-4 retention for new teams").
- Discovery inputs: interview notes, problem statements, support themes (paths or links).
- Ideas already on the table.

## Steps

1. Put the outcome at the root. If it is a feature or an output, push back and rewrite it as a behaviour change.
2. List opportunities as customer needs or pains in the customer's language, each linked to the evidence that surfaced it. Mark unsupported ones "(no evidence yet)".
3. Group overlapping opportunities; keep 3-7 at the top level.
4. Under each opportunity, place 1-3 candidate solutions, including ideas already on the table.
5. Under each solution, write the cheapest experiment that could disprove its riskiest assumption (fake door, concierge test, prototype test, data pull). Name the assumption.
6. Pick one opportunity to focus on and state why, with reference to evidence and outcome impact.
7. Fill [template.md](template.md).

## Output

`docs/product/discovery/opportunity-tree-<slug>.md`

## Never

- Never put solutions at the opportunity level.
- Never list an experiment without the assumption it tests.
- Never invent evidence to fill a branch.
