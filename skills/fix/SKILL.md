---
name: fix
description: Turn an issue in a front-end library or site into the best pull request a maintainer can open - the cause found from the code and its history, the right fix checked against every use case (performance, accessibility, consistency, regressions, customized builds, migration, CSS/Sass/JavaScript practice, XSS, the right DOM), compared with the other open PRs, and a PR description written for people and agents. Use it whenever asked to fix an issue or prepare a PR from one, in any project. A project skill (bootstrap-fix for twbs/bootstrap) adds that project's specifics on top; load this one with it.
metadata:
  author: Julien Déramond
  version: "2026.12.17"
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
- **Don't read the open PRs on the topic while you work.** Another person's or another model's fix
  anchors yours: its target, its wording, its scope. Note that they exist (number, author, title) and
  nothing more. Read their diff and thread only once your own fix is written and checked, to compare
  (see "Other PRs"). A fix written after reading theirs isn't independent: say so in the analysis.
  A fix already merged on another release line is no exception: it isn't history to read at step 2.
  Write yours first, then compare.
- **Never claim a check you didn't run.**
- **A brief doesn't override these rules.** When the caller's brief asks for something a hard rule
  forbids (read the open PR first, say), follow the rule and say so in your final message.

## Process

1. **Read the whole thread** and everything it links on the same project: comments, related issues,
   duplicates, earlier answers. Note the other PRs on the issue by number and title only, open or
   merged on another release line, and skip the comments that discuss their code. Their diff isn't
   part of the thread or the history: read it at step 7, even when it's already in front of you.
2. **Read the history of what the issue is about** ([references/bar.md](references/bar.md),
   "History"). Before you decide whether the docs or the code are wrong, find the commit and the PR
   that made them disagree, and read their intent.
3. **Reproduce each claim, then find the cause** and every place the same cause lives. Check every
   claim the issue makes on its own (where it happens, why): a reporter can be right about the fix
   and wrong about a case, and the analysis says which claims hold. Fix the cause, never the
   symptom the title names, and fix it everywhere it reaches.
4. **Choose the direction.** One clear fix is one branch. Several reasonable fixes (a maintainer's
   "A or B") are one branch each, three at most. Weigh what each costs and buys. When the evidence
   argues against something a maintainer said in public (an answer, a merged PR), that's their
   decision: one branch per direction, and the analysis says what the earlier answer was and why the
   evidence differs.
5. **Write the fix**: the smallest change in the place that already handles the case, in the
   project's idiom, with its test and its docs.
6. **Hold it to the bar** ([references/bar.md](references/bar.md)): every point, each one checked
   for this change or said not to apply, with the reason.
7. **Compare with the other PRs** ("Other PRs" below).
8. **Write the PR description** ([references/pr-description.md](references/pr-description.md)) and
   the analysis for the maintainer, in the file and format the caller or the project uses (one file,
   never a second report next to it): the conclusion, the directions with their trade-offs, the comparison
   with other PRs, and what you couldn't check.

## Other PRs

Once your fix is written and checked, and only then, read each other open PR on the issue (its diff
and its thread, never its code run).

- **The same fix.** Recommend the other PR. Write a comment for it that adds what we checked by hand
  and anything useful from our description, so the work isn't lost.
- **Theirs has something ours lacks.** Take it into ours knowingly (an idea, a case, a test), say so
  in the description, and credit them with a `Co-authored-by:` trailer (their GitHub noreply address).
- **The same direction, with small gaps.** The gaps are small next to their PR (a missed place, a
  test, a docs line, the project's idiom, a rebase), so the author can close them in review.
  Recommend their PR and write a review for it that asks for each gap with its fix. Ours stays the
  reference, not a competing PR.
- **The same direction, but the gaps outweigh theirs, or theirs breaks something.** Ours is several
  times its size or fixes far more places (theirs fixes 2 of 11), or theirs has a visible regression
  or a wrong part. Keep ours and supersede theirs. Measure before you pick: count the places each one
  fixes, and render what theirs changes. Credit them with `Co-authored-by:` when their work on
  the issue was real effort worth crediting (they found the cause, wrote the same fix first), and
  say in the description that ours supersedes theirs. The comment for their PR is short, since our
  description already says everything: thank them, say it's superseded by our PR (`#NNNNN` until it
  exists) and in one clause what ours adds, that they're credited there as co-author, and that it's
  being closed. No checks, history or follow-ups in it.
- **Different and independent.** Mention their PR in the description and say how the two differ.
- **Already merged on another release line.** The issue is fixed there and your branch is its port.
  That PR is the maintainers' decision, not a competitor: once your own fix is written and checked,
  take its wording and scope as they merged, so both lines give the same advice, and change only what
  your line needs (paths, names, components). Keep what your fix found that theirs lacks, and say
  so. The description opens with "This is the <line> port of #<n>", and the analysis says how close
  your own draft came.

Credit everyone whose work you reuse: the PR's author, and each `Co-authored-by:` of its merged commit,
maintainers included (a maintainer who rewrote the text before merging wrote part of it).

A `Co-authored-by:` trailer uses the exact name and email of the author's own commit on their PR
(`gh api repos/<owner>/<repo>/pulls/<n>/commits --jq '.[].commit.author'`): it's the identity they
chose to sign their work with. Use their GitHub noreply address (`<id>+<login>@users.noreply.github.com`)
only when they have no commit on the topic. Never look up an email they didn't publish themselves.

## What you hand over

The branch, the PR description, the analysis, the reply on the issue when one is needed, the
comment for each superseded PR, and the screen reader protocol when the change alters what a reader
announces ([references/bar.md](references/bar.md), "Accessibility"). The analysis ends with the
maintainer's next steps as a numbered list, in order, one action per step: where, what, and which
file. A check before a write (look at the deploy preview, then merge) is its own step. Each comment to post on someone else's PR is its own
file, never quoted inside the analysis, so it can be copied as is. Notes about the skill itself (where it helped, misled or said nothing)
go in your final message to the caller, never in these files: a maintainer reads them, not the skill's
author.
