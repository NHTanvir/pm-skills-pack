---
name: discovery-interview-guide
description: Build a customer discovery interview guide built on past-behaviour questions, plus a note template for each interview, so findings are evidence rather than opinions.
---

# discovery-interview-guide

## When to use

Before talking to customers about a problem area, or when someone asks "what should we ask users?".

## Ask for

- The learning goal: what decision will these interviews inform?
- Who to interview (segment, role, recent behaviour that qualifies them).
- Interview length (default 30 minutes).
- What you already believe, so the guide can test it instead of confirming it.

## Steps

1. Write the learning goal and 2-4 assumptions to test.
2. Draft screener criteria based on recent behaviour ("exported a report in the last 30 days"), not demographics alone.
3. Write the guide in four parts: warm-up (2 min), the last time it happened (most of the time), workarounds and cost, wrap-up.
4. Use past-behaviour questions only: "Tell me about the last time you...", "What did you do next?", "What did that cost you?". Add one follow-up probe per question ("Why was that hard?", "Can you show me?").
5. Remove every question that is hypothetical ("Would you use...?"), leading ("Don't you hate...?") or asks for a price or feature wish.
6. Fill [template.md](template.md) with the guide and the per-interview note section.

## Output

Guide: `docs/product/discovery/<slug>-guide.md`. Notes: one file per interview at `docs/product/discovery/notes/<YYYY-MM-DD>-<participant-code>.md` using the note section of the template.

## Never

- Never ask people to predict their future behaviour or design the solution.
- Never record names or contact details in notes; use participant codes.
- Never summarise interviews that have not happened.
