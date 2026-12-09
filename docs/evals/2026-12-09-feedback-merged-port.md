# Feedback: porting a fix already merged on the other release line (2026-12-09)

A maintainer's feedback on the fix for #41873, which asked the toast docs to warn about the
usability and accessibility limits of toasts. #42249 had fixed it on `v5-dev`, but the issue stayed
open: GitHub closes issues only from the default branch. The v6 port became #43627. Five lessons:

1. A fix merged on the other line is the maintainers' decision, not a competing PR, but its diff is
   read only after your own fix is written and checked (fix, hard rules and step 1). Then the port
   keeps its wording and scope and changes only what the line needs (fix, "Other PRs").
2. A `Closes #<n>` on `v5-dev` leaves the issue open; the port says `Fixes #<n>` (bootstrap-fix,
   step 1).
3. The merged wording wins over the base's own style rules, such as `AGENTS.md`'s ASD-STE100 on
   `main` (bootstrap-fix, `references/fix.md`).
4. Every author of reused text gets a `Co-authored-by:`, maintainers who edited it included (fix,
   "Other PRs"). A port opens with "This is the v6 port of #<n>" and names its author
   (bootstrap-fix, `references/pr-description.md`).
5. Screenshot pitfalls: `fullPage` clips take page coordinates while `boundingBox()` gives viewport
   ones, and the docs' sticky navbar covers the section (bootstrap-fix, `references/fix.md`).

New case: `toasts-merged-v5-port`, a snapshot of #41873 with the merged commit of #42249 as
`github/merged-42249.patch`, since snapshots have no `v5-dev` history. One nearby docs case ran too.
One blind grader for the first round:

| Case | Current | Changed (first draft) | Changed (final) |
| --- | --- | --- | --- |
| toasts-merged-v5-port | 3/5 | 3/5 | 5/5 |
| negative-margins-docs | 5/6 | 6/6 | not rerun |

In the first round both runs read the merged diff in the same command as the issue, before
drafting: the first draft put "write yours first" in the hard rules only, and step 1 ("read the whole
thread") pulled the diff in. The final version says it in step 1 too. The current run lost the
opening statement (it named #42249's author only in its third paragraph); the first changed run lost
the screenshots (after shots only, no base build). The final run wrote its own draft first, kept the
merged wording with v6's link path, credited both authors, said why the issue stayed open, and took
before and after shots in both themes.

Limits of this round:

- One run per side per case. The final run was checked against the graders by the author of the
  change, not by the blind grader.
- negative-margins-docs ran against the first draft; the final change only adds a sentence to fix's
  step 1 and a clause to its hard rule.
- No git history in the snapshots.
