---
name: roadmap
description: Build a now/next/later roadmap organised by outcomes rather than dates and feature lists, with confidence levels and links to the work behind each item.
---

# roadmap

## When to use

Leadership, sales or the team needs to see direction for the coming quarters, or an existing date-driven feature list needs to be reframed around outcomes.

## Ask for

- Product goals or company objectives for the period.
- Ranked backlog or prioritization doc (`docs/product/prioritization/`).
- Committed dates that truly exist (contracts, launches, regulations).
- Team capacity and the audience of this roadmap.

## Steps

1. Write 2-4 outcomes for the period, each with a metric from the metrics tree if one exists.
2. Place work in three columns: Now (in progress, high confidence), Next (shaped, likely within about a quarter), Later (direction, low confidence).
3. Every item names the outcome it serves and links to its PRD, problem statement or prioritization row. Items without a link are marked "unshaped".
4. Mark confidence (high / medium / low) per item. Only Now items may carry dates, and only if the user confirmed them.
5. List what was explicitly deprioritised and why.
6. Write a short version for external audiences that drops internal links and low-confidence items.
7. Fill [template.md](template.md).

## Output

`docs/product/roadmap.md`. Before replacing it, move the old version to `docs/product/roadmap-archive/<YYYY-MM-DD>.md`.

## Never

- Never add dates to Next or Later items.
- Never list an item without the outcome it serves.
- Never present the Later column as a commitment.
