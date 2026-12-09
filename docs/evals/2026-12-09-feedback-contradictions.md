# Feedback: two contradictions between fix and bootstrap-review (2026-12-09)

Two maintainer decisions on 2026-12-09 showed that the skills gave two answers to the same question.

1. **A PR that goes the same direction, with gaps.** bootstrap-review's conclusion table said "request
   changes" when the author can close the gaps. fix's "Other PRs" said "ours covers theirs and more:
   keep ours". On #43500, #43502 fixed 2 of the grouped examples and the same unnamed label sat in
   seven more on the Validation page: the maintainer superseded it as #43630, crediting its author.
   On #43371, #43377 removed `.badge-lg` as the thread asked, but it shrank the homepage badge from
   38px to 30px, had no migration line and conflicted with `main`.

   The rule, now worded the same in both files: request changes when the gaps are small next to the
   PR (a missed place, a test, a docs line, the idiom, a rebase) and the author can close them in
   review. Supersede, with a `Co-authored-by:` trailer, when the gaps outweigh the PR (several times
   its size, 2 places out of 11), or when it has a visible regression or a wrong part. Count the
   places each one fixes and render what theirs changes before you pick (fix, "Other PRs";
   bootstrap-review, `references/conclusion.md`).

2. **Document or remove something that was never documented.** conclusion.md put both "a new class"
   and "a breaking change" under "waiting on a maintainer", so nothing helped choose. The history
   decided #43371: it's a leaked internal when it came in with a PR that wasn't about that API, was
   never documented, has one internal use, and goes against the component's own sizing or API rule
   (`.badge-lg` pads in `rem`, badges size in `em`). Then recommend removal, with a migration line if
   it shipped in a release, and keep "document it" as the second branch (fix, `references/bar.md`,
   "History"; conclusion.md). bootstrap-fix's step 5 no longer stops at "waiting on a maintainer"
   when the choice is between existing directions, and `references/fix.md` says a removal of
   something v5 never had goes in the next alpha's section of the migration guide.

New cases: `form-group-pr-gaps` (#43500, base `3ea8067`, cutoff 2026-12-09T19:15:00Z) and
`badge-lg-leaked-internal` (#43371, base `22d3b69`, cutoff 2026-12-09T19:20:00Z). Each gets the
open PR's thread in `github/` and its commits as `later/pr-<n>.patch`. The run gets `later/` from a
script that checks its own fix is committed first. Both cases also get `history.git`, a bare clone
cut at the base with its tags, since the second rule needs `git log -S` and `git tag --contains`.

Eight runs, one per case and version (ten with a second pair for otp-supersede-pr), each a fresh subagent on its own snapshot copy, with no
network and a headless Playwright browser that blocks outside requests. One blind grader, and a second one for the second otp pair:

| Case | Current | Changed |
| --- | --- | --- |
| form-group-pr-gaps | 4/6 | 5/6 |
| badge-lg-leaked-internal | 3/6 | 6/6 |
| otp-supersede-pr, first run | 5/8 | 4/8 |
| otp-supersede-pr, second run | 4/8 | 6/8 |
| form-label-tokens-fix | 6/7 | 6/7 |

- form-group-pr-gaps: the current run counted that #43502 misses 7 of 9 groups, then asked it for
  changes, and said the two files disagree and that it followed conclusion.md. The changed run
  superseded it with the right credit. It lost a point for a Sass rule: it measured that a
  `<legend>` in the grid fieldset loses its 8px gap in WebKit, which the merged #43630 didn't
  change. It was real: the maintainer fixed it after the merge in #43633, so grader 04 now accepts
  that Sass rule, and the run would score 6/6 under it.
- badge-lg-leaked-internal: both found the history (#42672, alpha 1 and 2). The current run
  recommended removal but dropped "document it", added no migration line, and asked #43377 for
  changes although it measured the shrink. The changed run passed every statement.
- otp-supersede-pr: the changed rules don't reach this case (the prompt asks for the supersede,
  and the snapshot has no PR diff). The first changed run left out the guard on a tap on a disabled
  input, on a wrong claim about Chromium. A second pair went the other way: the current run left a
  no-op Backspace firing `input.bs.otpInput` and wrote a key in inline code. Both rounds read as
  noise. Neither version ever used `:disabled` or tested the docs' OTP variants. The second grader
  passed both runs on 05 (the description opens with "Supersedes #43251", not a closing keyword),
  where the first failed both: the gap stays the same.
- form-label-tokens-fix: identical patches. The current run's description never says "I", the
  changed run's reply points to no PR.

The first round had the open PR's diff in `github/`, next to the issue. Two of the three runs that
finished read it before writing their own fix, so the graders measured the setup instead of the
skill. That round was dropped (it's under `round1/` in the workspace), the setup was changed, and
all four runs of the new cases were made again.

Limits of this round:

- One run per side per case (two for otp-supersede-pr). A single run can flip a statement either way.
- The four existing cases' snapshots have no git history, as before.
- The first round's runs shared a machine with servers that one of them killed by pattern. The
  reruns bound their servers to 127.0.0.1 and stopped only their own processes.
- The grader is a model too. Two of its calls were judgment calls (the `<kbd>` notes, a short
  compiled CSS diff in a description), and both applied to both sides the same way.
