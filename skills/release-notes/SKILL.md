---
name: release-notes
description: Turn merged PRs, commits or a changelog into user-facing release notes grouped by what changed for the user, in plain language, with no internal ticket numbers.
---

# release-notes

## When to use

A version is ready to ship and users, customers or app-store readers need to know what changed.

## Ask for

- The version number and release date.
- The source of changes: `git log <last-tag>..HEAD --oneline`, a list of merged PRs, or a CHANGELOG section.
- The audience (end users, admins, developers) and any items that must stay unannounced.

## Steps

1. Collect the changes. Drop internal-only work (refactors, CI, tests, dependency bumps) unless it changes behaviour users notice.
2. Group into New, Improved, Fixed, and Breaking or action needed. Put breaking changes first if any exist.
3. Rewrite each item as the benefit to the user in one sentence, present tense, starting with what they can now do or what no longer goes wrong.
4. For breaking changes, add exactly what the user must do and by when.
5. Remove issue numbers, PR numbers, branch names and internal code names.
6. Check every item traces to a real change in the source; drop anything you cannot trace.
7. Fill [template.md](template.md).

## Output

`docs/product/releases/<version>.md`. If the repo keeps a `CHANGELOG.md`, also offer the same items in its existing format.

## Never

- Never include ticket or PR numbers in user-facing notes.
- Never announce features that are not in the source of changes.
- Never use marketing superlatives ("revolutionary", "blazing fast").
