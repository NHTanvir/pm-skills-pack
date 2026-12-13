---
name: stakeholder-update
description: Write a short weekly stakeholder update - progress against outcomes, risks, and the decisions needed from readers - built from the repo's product docs and recent work.
---

# stakeholder-update

## When to use

Weekly or bi-weekly status reporting, or before a steering meeting.

## Ask for

- The audience and what they care about.
- The period covered.
- Sources: merged PRs, closed issues, experiment results, metric values. Paths, links or pasted text.
- Decisions you need from readers, with a deadline.

## Steps

1. Lead with a three-line summary: overall status (on track / at risk / off track), the most important change since last update, and the top decision needed.
2. Report progress per outcome from the roadmap, not per task. Quote metric values only from given sources.
3. List shipped items with links.
4. List risks with owner, impact and next step.
5. Write "Decisions needed": each with options, your recommendation, and a decide-by date.
6. Keep it under 300 words. Move detail to links.
7. Fill [template.md](template.md).

## Output

`docs/product/updates/<YYYY-MM-DD>.md`. If the user wants to paste it into chat or email, also print it as plain text.

## Never

- Never mark something "on track" without evidence.
- Never bury a decision request below status details.
- Never invent progress, metrics or dates.
