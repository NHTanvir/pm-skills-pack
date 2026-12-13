---
name: prd-writer
description: Write a lean product requirements document (PRD) in the repo - problem, goals, scope, requirements with IDs, success metrics, risks - that a coding agent can build from.
---

# prd-writer

## When to use

A problem is agreed and the team needs one document that says what to build, why, and how success is measured. Also use it to update an existing PRD.

## Ask for

- The problem statement (path in `docs/product/problems/` if one exists) or a short description.
- Target users and the outcome metric.
- Must-haves, nice-to-haves, and explicit out-of-scope items.
- Constraints: deadline, platforms, compliance, dependencies.
- Who decides open questions.

## Steps

1. Read the linked problem statement and any discovery notes first. If there is none, write a three-line problem section and mark it "unvalidated".
2. Write goals as outcomes with a metric and target. If no target is given, write "Target: TBD" and list it under Open questions.
3. Number every requirement (`R1`, `R2`...), mark it Must / Should / Could, and phrase it as observable behaviour ("A team admin can export all members as CSV"). One behaviour per requirement.
4. Write non-goals so the coding agent will not build them.
5. Add edge cases, error states and permissions for each Must requirement.
6. List risks and dependencies with an owner.
7. Add a Stories section that lists "to be generated with user-stories" until stories exist, then link them.
8. Fill [template.md](template.md). Keep it under two pages; link out instead of pasting research.

## Output

`docs/product/prd/NNNN-<slug>.md`: NNNN is the next number after the highest file in that folder (start at 0001); slug is the feature name in kebab-case. When updating, edit the file in place and add a line to its Changelog section.

## Never

- Never specify UI pixels or implementation details unless they are a constraint.
- Never leave a requirement that cannot be tested.
- Never fill metrics, dates or quotes the user did not give; write TBD.
