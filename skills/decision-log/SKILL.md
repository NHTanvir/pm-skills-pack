---
name: decision-log
description: Record a product decision as a short numbered decision record - context, options considered, the choice, who decided, and when to revisit - so the team stops relitigating it.
---

# decision-log

## When to use

A product decision has been made or must be made: scope cuts, priority overrides, pricing changes, build versus buy, or anything people will later ask "why did we do this?".

## Ask for

- The decision or the question to decide.
- Options considered, including "do nothing".
- Evidence and constraints (links to PRDs, experiments, prioritization docs).
- Who decides and who was consulted.
- Status: proposed, decided, or superseded.

## Steps

1. Check `docs/product/decisions/` for an earlier record on the same topic. If one exists, the new record supersedes it: link both ways and set the old status to "superseded by NNNN".
2. Write the context in 3-5 sentences: what forced the decision now.
3. List 2-4 options with honest pros and cons. Include the option that was rejected loudest.
4. State the decision in one sentence, then the reasons, linking evidence.
5. Write consequences: what becomes easier, what becomes harder, what we accept.
6. Set a revisit trigger: a date or an observable condition.
7. Fill [template.md](template.md).

## Output

`docs/product/decisions/NNNN-<slug>.md`, where NNNN is the next number after the highest file in that folder (start at 0001).

## Never

- Never edit the reasoning of a decided record; supersede it with a new one.
- Never record a decision as made when its status is only proposed.
- Never attribute a decision to someone without the user confirming it.
