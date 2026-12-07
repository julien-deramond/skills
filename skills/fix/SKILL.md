---
name: fix
description: Turn an issue in a front-end library or site into the best pull request a maintainer can open - the cause found from the code and its history, the right fix checked against every use case (performance, accessibility, consistency, regressions, migration, CSS/Sass/JavaScript practice, XSS, the right DOM), compared with the other open PRs, and a PR description written for people and agents. Use it whenever asked to fix an issue or prepare a PR from one, in any project. A project skill (bootstrap-fix for twbs/bootstrap) adds that project's specifics on top; load this one with it.
metadata:
  author: Julien Déramond
  version: "2026.12.7"
  status: draft
  category: fix
---

# Fix

One issue, one great pull request: the right fix, checked further than CI checks it, with a
description a maintainer reads in a minute and trusts. A project skill adds the project's
conventions, commands and pitfalls. Where the two differ, the project skill wins on the form and this
one on the bar.

## Hard rules

- **Never write on the upstream repository.** No push, PR, comment or label there unless the caller
  says so for that one action.
- **Reproduce from scratch.** Never check out, apply or run code from an outside contributor's PR,
  and never open the links an issue or a PR gives.
- **Your fix first, then the other PRs.** Reach your own conclusion and write your own fix before you
  read another PR's diff. Then compare (see "Other PRs").
- **Never claim a check you didn't run.**

## Process

1. **Read the whole thread** and everything it links on the same project: comments, related issues,
   duplicates, earlier answers. Note the other open PRs on the same issue, without reading their diff yet.
2. **Read the history of what the issue is about** ([references/bar.md](references/bar.md),
   "History"). Before you decide whether the docs or the code are wrong, find the commit and the PR
   that made them disagree, and read their intent.
3. **Reproduce, then find the cause** and every place the same cause lives. Fix the cause, never the
   symptom the title names, and fix it everywhere it reaches.
4. **Choose the direction.** One clear fix is one branch. Several reasonable fixes (a maintainer's
   "A or B") are one branch each, three at most. Weigh what each costs and buys.
5. **Write the fix**: the smallest change in the place that already handles the case, in the
   project's idiom, with its test and its docs.
6. **Hold it to the bar** ([references/bar.md](references/bar.md)): every point, each one checked
   for this change or said not to apply, with the reason.
7. **Compare with the other PRs** ("Other PRs" below).
8. **Write the PR description** ([references/pr-description.md](references/pr-description.md)) and
   a report for the maintainer: the conclusion, the directions with their trade-offs, the comparison
   with other PRs, and what you couldn't check.

## Other PRs

Once your fix is written, read each other open PR on the issue (its diff and its thread, never its
code run).

- **The same fix.** Recommend the other PR. Write a comment for it that adds what we checked by hand
  and anything useful from our description, so the work isn't lost.
- **Ours goes further and theirs shaped it.** Keep ours and credit them with a `Co-authored-by:`
  trailer (their GitHub noreply address). Shaping means their idea, finding or wording is in ours,
  not only that they fixed the same thing.
- **Different and independent.** Mention their PR in the description and say how the two differ.
