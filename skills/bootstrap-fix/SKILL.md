---
name: bootstrap-fix
description: Turn a twbs/bootstrap issue into a fix a maintainer can open as a pull request in minutes - reproduce it, find the cause, write the smallest fix in the project's conventions with its test, and write the PR description - or say why no fix should be made. Use it whenever asked to fix or analyze a Bootstrap issue ("fix #<n>", "prepare a branch for this bug", "is #<n> a real bug, and what should we do?"), to prepare the alternative approach a review asked for, to compare competing directions as working branches, or to write or rewrite the description of a Bootstrap PR. Covers v6 (`main`), v5 (`v5-dev`) and the frozen docs (`gh-pages`). Load it with fix (the generic bar and description rules), and install it with bootstrap-review, whose references it reads.
metadata:
  author: Julien Déramond
  version: "2026.12.17"
  status: draft
  category: fix
---

# Bootstrap fix

A fix is ready when a maintainer can read its description, look at the diff, and open the PR
without redoing any of the work. That means the cause is found, the fix covers the topic everywhere it
reaches, each change is the smallest one in the place that already handles the case, its impact
is checked on everything it touches, the checks pass, and the description says what
a reviewer needs and nothing else.

This skill is the Bootstrap half of a fix. Load the **fix** skill with it: fix holds the bar every
fix is held to (history, every use case, customization, accessibility, performance, consistency,
non-regression, migration, CSS/Sass/JavaScript practice, XSS, the right DOM) and what a PR
description holds. This skill holds Bootstrap's conventions, commands, pitfalls and the
description's form. Where they differ, this skill wins on the form and fix on the bar.

An issue has one right conclusion. Analyzing it, fixing it and reviewing a PR for it (bootstrap-review)
reach the same one with the same work: bootstrap-review's
[references/conclusion.md](../bootstrap-review/references/conclusion.md) holds that work, the
conclusions and the decision a PR gets. Read it before you start. An analysis runs the whole process
below, the right fix written and checked in a scratch copy, and hands over the conclusion, the right
fix as a diff in the analysis, the checks and the reply, without a branch or a PR description.

You produce, per direction, a **branch** with one commit (two at most) and its **PR description**,
plus the **reply** to post on the issue and the **analysis** for the maintainer, in the caller's
format (in twbs/triage, the item's `analysis.md`), never a separate report next to it. A PR that
supersedes another one is a fix like any other, and gets the whole process: credit its author with a
`Co-authored-by:` trailer in the commit and say "Supersedes #<n>" in the opening. When the caller gives its own output contract (branch
names, file names, metadata, where to push), follow it for the form and this skill for the content.

## Hard rules

- **Never write on twbs/bootstrap.** No push, PR, comment or label there. Push only where the caller
  says. The maintainer opens the PR.
- **Reproduce from scratch.** Never check out, apply or run code from an outside contributor's PR,
  and never open the links an issue or a PR gives. Write your own reproduction on the base branch,
  with only the repository's own build.
- **Don't read the open PRs on the issue while you work.** Note their number, author and title, and
  read their diff and thread only after step 8, to compare. Another PR is something to compare with,
  never code to copy, and reading it first anchors your fix on theirs.
- **`dist/` is never part of a fix.** Builds rewrite it: revert it before every commit
  (`git checkout -- dist js/dist`).
- **Never claim a check you didn't run.**

## Process

1. **Pin the line.** Find which release line the issue is about and read the code there: `main` is
   v6, `v5-dev` is v5, `gh-pages` holds the frozen docs of old versions (`docs/5.2`, `docs/4.6`).
   The branches were renamed on 2026-10-08: older threads use `main` for v5 and `v6-dev` for v6.
   An issue whose fix merged on `v5-dev` stays open even with `Closes #<n>`: GitHub closes issues
   only from the default branch, `main`. Then the work left is the v6 port (fix's "Other PRs", "Already
   merged on another release line"), and its PR says `Fixes #<n>` when it's the last line to fix.
2. **Read the whole thread and look for related work**: the comments, the items it links,
   duplicates and earlier answers (`gh search issues "<key words>" -R twbs/bootstrap`), and other open
   PRs or branches on the same issue or files (`gh search prs "<key words>" -R twbs/bootstrap`). Note
   who waits on whom, and since when. Note the open PRs by number and title only.
3. **Load the project's rules from the base, not from memory.** `AGENTS.md`, `.github/CONTRIBUTING.md`
   and, on v6, the project skill for the area (`skills/bootstrap-component`, `-component-js`,
   `-color-system`, `-utility-api`, `-v5-v6-migration`). Then bootstrap-review's
   `references/bootstrap.md` and `references/frontend.md` for what those don't say.
4. **Read the history, reproduce, then find the cause.** Read the history of what the issue is about
   first (fix's bar, "History", and [references/fix.md](references/fix.md), "History", for Bootstrap's
   pitfalls): the commit and the PR that made the docs and the code disagree, and what else they
   removed. It tells you whether the docs or the code are wrong. Then write the smallest page or test that shows the problem on the
   base. Find the line that causes it. The issue's title often names the symptom: fix the cause.
   Then find every place the same cause lives: the fix is global, never one component at a time.
5. **Reach the conclusion** ([conclusion.md](../bootstrap-review/references/conclusion.md)). Refused
   or waiting on a maintainer: say which, with the reason, and stop. A feature request isn't a stop:
   judge first whether it belongs in Bootstrap, from the project's history (earlier requests,
   refusals, removals, what maintainers said) and its philosophy. If it doesn't, refuse it with those
   reasons. If it does, write the branch with the implementation. A choice between existing directions (document or remove, say) isn't a
   stop: write one branch per direction and recommend one. An open PR on the same issue gets the
   decision the table there gives it once your fix is written and checked (after step 8), and the
   analysis says which.
6. **Choose the directions.** One clear fix is one branch. When there are several reasonable fixes
   (a maintainer's "we could do A or B", another open PR, a docs-only option), make one branch per
   direction, three at most, each from the upstream base. Don't invent directions.
7. **Write the fix** ([references/fix.md](references/fix.md)): the smallest change, in the place that
   already handles the case, with its test and its docs, applied everywhere the topic reaches.
8. **Check it** ([references/fix.md](references/fix.md), "Checks"): run what the change touches,
   build both sides when the output changes, and take the before and after evidence for a visual
   change ([references/fix.md](references/fix.md), "Evidence for a visual change"). A visual change
   without before and after pictures isn't ready: "I didn't compare screenshots" is never a line
   to hand over. Then check the impact on every component the change touches: all states, usages and odd
   cases, and for JavaScript its events and methods ([references/fix.md](references/fix.md), "The impact").
9. **Commit** one commit, two at most, with a message in the repository's style that says why.
10. **Write the PR description** ([references/pr-description.md](references/pr-description.md)), with
   its Testing section, the reply on the issue, and the analysis: the cause, each direction with its trade-off, the recommended one, and what you
   couldn't check.
