---
name: user-stories
description: Turn a PRD or feature idea into small INVEST user stories with Given/When/Then acceptance criteria that a coding agent can turn directly into tests.
---

# user-stories

## When to use

A PRD or feature needs to be split into buildable pieces, or a story lacks testable acceptance criteria.

## Ask for

- The PRD path (`docs/product/prd/...`) or the feature description.
- User roles involved.
- Anything already built that stories should reuse.

## Steps

1. Read the PRD. Map each Must and Should requirement (`R1`...) to one or more stories; every story names the requirement it covers.
2. Write each story as "As a <role>, I want <capability>, so that <benefit>." The role is a real role from the PRD.
3. Check INVEST: independent, negotiable, valuable, estimable, small (fits in a few days), testable. Split stories that fail "small" by workflow step, data variation, or happy path versus errors.
4. Write 2-6 acceptance criteria per story in Given/When/Then form. Each must be checkable by an automated test: concrete values, no "fast" or "easy".
5. Add at least one error or permission criterion per story where it applies.
6. List out-of-scope notes so nobody gold-plates.
7. Fill [template.md](template.md) once per story, in build order. Update the PRD's Stories section with links.

## Output

`docs/product/stories/NNNN-<slug>.md`, one file per story; NNNN continues from the highest number in that folder. A coding agent should be able to turn each Given/When/Then block into one test.

## Never

- Never write technical tasks ("create table") as user stories.
- Never use vague criteria such as "works well" or "is intuitive".
- Never create a story that does not trace to a requirement or a stated need.
