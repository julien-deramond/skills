# One conclusion per issue

An issue has one right conclusion. Analyzing the issue, fixing it and reviewing a PR for it are three
ways to reach that conclusion. All three reach the same one, with the same work. Only what you hand
over differs: an analysis gives the conclusion, a fix gives the branch, a review gives the decision on
the PR.

## The same work, whatever the way in

Do all of it before you decide, in this order:

1. **Read the whole thread and look for related work.** The issue, its comments, the items it links,
   duplicates and earlier answers (`gh search issues "<key words>" -R twbs/bootstrap`), and other open
   PRs or branches on the same issue or the same files (`gh search prs "<key words>" -R twbs/bootstrap`).
   Note who waits on whom, and since when. When a search isn't possible, say so.
2. **Pin the release line and load the project's rules from the base**, not from memory.
3. **Reproduce from scratch on the base**, find the cause in the code, then every place the same cause
   lives (sibling components, every size and variant, the docs examples, RTL copies).
4. **Reach the conclusion** (below).
5. **When it's confirmed, define the right fix**: the smallest change in the place that already handles
   the case, every place the cause lives, its test, its docs, and the backport to the other release line.
6. **Check the right fix.** Write it in a scratch copy of the base even when you hand over no branch,
   and check it the way a fix is checked: the checks the change touches, the compiled CSS diff from a
   build of both sides, before and after evidence for a visual change, and the impact on every
   component it touches (all states, sizes, variants, docs usages and odd cases, and for JavaScript
   its events and methods, counted on both sides). A review runs the same checks on the PR's change,
   rebuilt from scratch when the PR is untrusted.
7. **Try to disprove each claim** before you keep it.

**Stop early for the same reasons on every way in**, and give the reason: the item is suspicious, it's a
question, a duplicate or already fixed (with the link), it doesn't reproduce, it's a feature that doesn't
belong in Bootstrap, or, for a PR, it doesn't build, fails lint, or targets the wrong branch or
repository. Don't run the rest of the work after a stop.

**Judge a feature before you build or review it.** A new class, option, variable, utility or component
is a feature. First decide whether it belongs in Bootstrap, from its history (earlier requests for it,
refusals, removals, what maintainers said, in issues, PRs and commits) and the project's philosophy
(what belongs in the core, and what a project can add for itself with the Sass maps and the utility
API). If it doesn't belong, refuse it with those reasons and the pointer. If it does, write the branch
with the implementation for an issue, or review the code for a PR. A feature doesn't wait for a
maintainer's yes.

## The conclusion

One of these, with its evidence:

- **Refused**, with one reason: by design (the docs say so), already fixed (the commit or PR), can't
  reproduce, a duplicate (the issue), a question or a support request, out of scope, a feature that doesn't
  belong in Bootstrap, a breaking change on v5, or more code than the problem justifies.
- **Waiting on a maintainer**: a choice of scope, design or breaking change. Give the options and
  the one you recommend. When the options are implementations, each one is a direction.
  Opinions in the thread aren't a maintainer's answer. When the choice is to document or remove
  something that exists but was never documented, its history picks the one you recommend. It's a
  leaked internal when it came in with a PR that wasn't about that API, was never documented, has
  one internal use, and goes against the component's own sizing or API rule (badges size in `em`
  with their text, but `.badge-lg` pads in `rem`). Then recommend removal, with a migration line
  when it shipped in a release, and keep "document it" as the second branch.
- **Confirmed**: the bug, its cause, and the right fix. When there are several reasonable fixes, the
  directions (three at most) and the recommended one. Don't invent directions: one clear fix is one.

## A PR against the conclusion

Reach the issue's conclusion on your own first, then measure the PR against it. With no linked issue,
the PR's description is the issue.

A confirmed bug whose fixes differ in design still doesn't wait on a maintainer. When the PR takes
one of the reasonable directions, measure it against that one and ask for its gaps; recommend
another only when the PR's can't fix the cause. Name the choice in the report so a maintainer can
overrule it.

| The PR against the conclusion | Decision |
| --- | --- |
| The issue is refused, or waits on a maintainer | Close or comment, with the reason and the pointer (the docs, the duplicate, the issue to discuss first, or how a project gets it today without the change, such as the Utilities API for a new utility) |
| The same fix: the same cause, every place it lives, its test and docs, nothing else, checks pass | Approve, with optional suggestions at most |
| The same direction, and the gaps are small next to the PR (a missed place, a test, a docs line, the project's idiom, a rebase), so the author can close them in review | Request changes, each gap with its fix |
| The same direction, but the gaps outweigh the PR (the right fix is several times its size, or it fixes 2 places of 11), or it has a visible regression or a wrong part; or the fix is wrong; or the author stopped answering. And the work is worth keeping (the cause, the report, the tests, the same change first). Count the places each fix covers, and render what the PR changes, before you pick | Supersede it: the right fix on a branch of your own, with the author in a `Co-authored-by:` trailer and "Supersedes #<n>" in its description. The review says so and thanks the author |
| Far from the conclusion, with nothing to keep | Close, with the reason and the pointer to the right fix |
| A maintainer's open PR already fixes the same issue and says it supersedes this one | Close this one as superseded, with the pointer. Review the maintainer's PR for what it misses, and say how long the author has had no answer |
| The PR merged or closed during the review, or before it started | See below |

## A PR that merged or closed

Check the PR's state again before you write the report, and once more before you hand it over. When
it merged or closed:

- Keep the measurements, and redo them on the merged commit when it differs from the one you
  reviewed. Say in the report what merged, the commit and when.
- Drop the review text to post: there's nobody left to read it. Keep only a note a maintainer could
  still use (a release-note sentence, a follow-up).
- When an earlier review asked for changes, say which landed in the merge, which didn't, what is left
  and which item carries it (a follow-up PR or issue).
- A PR that merged before the review started gets the same: the conclusion is measured against what
  is now on the branch.

## An earlier conclusion

When an analysis, a fix or a review of the same issue already exists, do the work anyway, then compare.
When yours differs, say which one is right and why. Also read the other findings on the same files and
lines (sibling folders and earlier reviews) and say whether yours agrees: a helper approved on one
case may have an overflow or browser case already measured elsewhere.

A re-run starts from what moved since the last one:

- **The base.** List what landed on it on the touched files (`git log <old base>..origin/<base> --
  <paths>`), and redo the measurements those commits can move, sizes and budgets included.
- **The head.** When neither the head nor the touched base files moved, re-run the probes and the
  tests, and say the rest carries over from the earlier run rather than redoing it.
- **Our own earlier branch.** It's our work, not another PR to keep out of view: rebase it on today's
  base, check it in full, and keep its `Co-authored-by:` trailers. Rewrite it only when the base
  change makes it wrong, and say which you did.
- **Engines.** Record the browser and engine versions with every measurement, since a Playwright
  update alone can change a number.
