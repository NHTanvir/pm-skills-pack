---
name: competitive-snapshot
description: Write a dated competitive snapshot where every claim about a competitor carries a source link, separating verified facts from inference.
---

# competitive-snapshot

## When to use

Before positioning, pricing or roadmap decisions, or when someone asks "how do we compare to X?".

## Ask for

- The competitors (2-5) and the decision this snapshot serves.
- Sources the user already has: pricing pages, docs, changelogs, reviews, sales notes.
- Whether you may browse the web. If not, work only from provided sources.

## Steps

1. Define 5-8 comparison dimensions that matter to the decision (target customer, core jobs, pricing model, key limits, integrations, licence).
2. For each competitor and dimension, record a fact with a source link and the date you checked it. If no source exists, write "unknown"; do not fill from memory.
3. Separate facts from inference: put interpretations in a "What this means" section, labelled as opinion.
4. Write where we win, where we lose, and where it does not matter to the target customer.
5. Note what to monitor and when to refresh (default: 90 days).
6. Fill [template.md](template.md).

## Output

`docs/product/competitive/<YYYY-MM-DD>-<slug>.md`

## Never

- Never state a competitor fact without a link and a checked date.
- Never copy competitor text or assets into the doc beyond short quoted facts.
- Never present sales anecdotes as verified facts; label them.
