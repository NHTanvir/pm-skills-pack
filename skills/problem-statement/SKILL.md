---
name: problem-statement
description: Write a one-page problem statement - who has the problem, what hurts, the evidence, and what is out of scope - before anyone writes a PRD or code.
---

# problem-statement

## When to use

A request arrives as a solution ("add a dashboard") or a vague pain ("onboarding is bad"), and nobody has written down who suffers and how we know.

## Ask for

- Who is affected: a specific segment or role, not "users".
- What they are trying to do and what goes wrong.
- Evidence: tickets, interview notes, analytics, sales calls. Links or file paths.
- What would change for them if it were solved.
- Known constraints and anything explicitly out of scope.

## Steps

1. Restate the request as a problem in one sentence: "[Who] cannot [job] because [obstacle], which costs [impact]."
2. Sort each piece of evidence into: observed behaviour, stated opinion, or assumption. Label it that way in the doc.
3. Size the impact only with numbers the user gave or that are linked. If there are none, write "Not measured" and add it to Open questions.
4. List non-goals: at least two things this work will not solve.
5. Write success signals as observable changes, not features.
6. Fill [template.md](template.md) and save it.

## Output

`docs/product/problems/NNNN-<slug>.md`, where NNNN is the next number after the highest one in that folder (start at 0001) and the slug is the title in kebab-case.

## Never

- Never name a solution in the problem sentence.
- Never present an assumption as evidence.
- Never invent user quotes or numbers.
