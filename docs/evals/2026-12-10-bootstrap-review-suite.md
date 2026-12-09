# bootstrap-review suite (2026-12-10)

The whole bootstrap-review suite, run on the skill as it was on 2026-12-01 and on `main`, then three
edits for what `main` still failed. The review side hadn't been measured since
[iteration 2](bootstrap-review-2026-10-31-iteration-2.md).

## Setup

- **Versions.** "Dec 1" is `bbc9058`, the last commit before 2026-12-01. "main" is `290b798`. Each
  was frozen with `git archive`, without `evals/`, and copied into every run folder.
- **Cases.** The 13 cases pinned in `evals/snapshots.tsv`, on the snapshots already built for
  iteration 2 and the 2026-10-31 feedback rounds (`scripts/bootstrap-pr-snapshot.py`).
- **Runs.** One fresh Opus subagent per case and version, about eight at a time, each in its own
  run folder with its own copy of the base and of its dependencies (`npm ci` per merge base, cloned
  in). No network, no `gh`. Builds and temporary files stayed in the run folder, servers bound
  127.0.0.1 on an ephemeral port and were stopped by PID, and browsers were headless Playwright with
  every outside request aborted. The runs read the frozen `SKILL.md` and references as files, never
  through the Skill tool. The PR's own code was never run: each run rewrote the change on the base.
- **Grading.** Blind: each case's two runs went to a grader as `A` and `B`, with the mapping kept
  apart and the run paths scrubbed from their outputs. One grader per four cases or fewer. The
  graders checked each main finding against the source at the reviewed commit and the merge base.

## The suite

Statements passed, from each blind grader's `grading.json`. "main + edits" is this branch, on the
cases rerun: the edits' own cases and two neighbours. Where a case ran more than once, each run is
listed.

| Case | Dec 1 | main | main + edits |
| --- | --- | --- | --- |
| css-grid-default-in-docs | 5/5 | 5/5 | not rerun |
| css-grid-variable-name | 4/4 | 4/4 | not rerun |
| cursor-utilities-feature | 3/4 | 3/4, 4/4, 3/4, 4/4 | 4/4, 4/4, 4/4 |
| datepicker-iso-submit | 4/6 | 4/6, 4/6 | 6/6, 6/6 |
| form-adorn-focus-ring (neighbour) | 7/7 | 7/7, 7/7 | 7/7, 7/7 |
| form-label-tokens-approve | 7/8 | 8/8 | not rerun |
| hardcoded-z-index | 4/4 | 4/4 | not rerun |
| is-selector-link-regressions | 4/5 | 5/5 | not rerun |
| nuget-prerelease-tags | 3/4 | 4/4 | not rerun |
| otp-readonly-guards | 5/9 | 6/9, 7/9, 6/9, 6/9 | 7/9, 6/9, 6/9 |
| radio-switch-radius-approve | 5/5 | 5/5 | not rerun |
| unused-sass-variables (neighbour) | 4/4 | 4/4, 4/4 | 4/4 |
| vertical-button-group-corners | 4/4 | 4/4 | not rerun |
| **Total, first round** | **59/69** | **63/69** | |

The first-round graders preferred `main` in 7 cases (4 clearly) and Dec 1 in 6 (1 clearly).

## What it says

- **main is ahead of Dec 1, by a little.** It gained on form-label-tokens (it found the other token
  map built but never output), is-selector (no wrong hover claim), nuget (it read how the workflows
  pin actions) and otp (a focused posted review). Dec 1 was clearly preferred once: on datepicker it
  measured the input group corners, which `main`'s run missed although `frontend.md` names that
  check in both versions.
- **Three things still failed on `main`:**
  - **datepicker-iso-submit, the decision.** Both versions said "comment, waiting on a maintainer"
    in every run, where the maintainer requested changes and kept the PR's hidden input. Both
    followed `conclusion.md`: a choice of design counts as waiting on a maintainer, and #43149 had
    no maintainer reply. But the bug was confirmed; only its fix had two designs.
  - **cursor-utilities-feature, the way forward.** Neither version told the author that a project
    can add cursor utilities itself with the Utilities API. Nothing in the skill asks for it: the
    pointer list for a close named the docs, the duplicate and the issue to discuss first.
  - **otp-readonly-guards, the events and the variants.** Neither counted `input.bs.otpInput` and
    `complete.bs.otpInput`, and neither checked the OTP variants the docs show. Both are already in
    `SKILL.md` step 6 and `conclusion.md`, as "count a component's events" and "variants, docs
    usages". The runs counted DOM events (`beforeinput`, `pointerdown`) and stopped there.

## The edits

All three are on `night/review-evals`. Each was rerun with and without it, on its case and on
neighbours, and graded blind.

1. **A confirmed bug doesn't wait on a maintainer because its fixes differ in design**
   (`conclusion.md`, Confirmed). When the PR takes one of the reasonable directions, the review
   measures it against that one and asks for its gaps; it recommends another only when the PR's
   can't fix the cause, and names the choice for a maintainer to overrule.
   - Evidence: datepicker 4/6 and 4/6 without it, 6/6 and 6/6 with it, both preferred clearly. Both
     edited runs requested changes and kept the hidden input; both `main` runs commented and waited.
   - The first draft said only "recommend one direction and measure the PR against it". Its run
     recommended a `formdata` design of its own and superseded the PR. That draft was dropped
     ungraded, and the final one says to keep the PR's direction when it's a reasonable one.
   - Neighbour: form-adorn-focus-ring, 7/7 on both sides, the edited run slightly preferred.
2. **The pointer for a close includes how a project gets it today without the change**, "such as
   the Utilities API for a new utility" (`conclusion.md`, the decision table).
   - Evidence: cursor-utilities-feature passed the Utilities API statement in 2 of 4 runs without
     it, and 3 of 3 with it. On the three paired reruns the edited run was preferred twice. One
     edited run claimed its snippet gave "exactly these classes" and left out `move`.
   - Neighbour: unused-sass-variables, 4/4 on both sides, the edited run slightly preferred.
3. **For JavaScript, count the component's own events** (`<event>.bs.<component>`, not only DOM
   events) on both sides, for an action that changes something and one that changes nothing
   (`SKILL.md` step 6).
   - Evidence, weak: otp's events statement passed in 1 of 4 runs without it and 2 of 3 with it.
     The totals are even (6.25 against 6.33 a run), and the graders preferred the edited run twice
     and `main` once, clearly: that edited run approved and left the fieldset case optional.
   - The tested version also said "variants (each one its docs page shows)". No run, with or
     without it, checked the variants, so that clause came out. The final text is the tested one
     minus that parenthesis.

One more sentence, from the check against `fix`: the supersede row now says "Count the places each
fix covers, and render what the PR changes, before you pick", as fix's "Other PRs" does since
2026-12-09. It ran in every edited run and touched no statement.

## conclusion.md against fix's "Other PRs"

The rule for a same-direction PR is worded the same in both since `290b798`: request changes when
the gaps are small next to the PR, supersede when they outweigh it or it has a visible regression.
What was left:

- fix says to count the places each one fixes and render what theirs changes before picking;
  `conclusion.md` didn't. Now it does (above).
- fix gives a co-author trailer when "their work on the issue was real effort worth crediting";
  `conclusion.md` puts the author in a trailer whenever it supersedes. They meet in practice, since
  `conclusion.md` supersedes only when "the work is worth keeping" and closes otherwise. Left as is.
- fix's comment on a superseded PR is short, with "no checks, history or follow-ups in it";
  `report.md` gives every posted review collapsed review notes. No case here supersedes, so nothing
  measured it. Left as is, and worth a case.

## Limits

- One run per side on the cases not rerun, so a single statement there can flip either way. The
  reruns show how much: `main` scored 3/4 and 4/4 on the same cursor snapshot, and 6/9 to 7/9 on
  otp.
- Graders vary too. The same `main` datepicker run scored 4/6 with one grader and 3/6 with another,
  which read "the decision in the first three sentences" more strictly. Two graders' summaries
  miscounted their own files; the table uses the files.
- The edits came from this round's failures, and the rerun cases are the ones they target. Only the
  neighbours check that nothing else moved, and only the first edit's final wording ran on a
  neighbour; the other two neighbours ran with its first draft.
- `bootstrap-fix` reads `conclusion.md` too. Its suite wasn't rerun with these edits.
- hardcoded-z-index ran without Playwright on both sides: that base's dependencies have none, and
  the later old-base runs got a copy in `tools/`. Both sides worked the stacking out from the
  compiled values.
- Playwright's Firefox didn't launch in this sandbox, so every run tested Chromium and WebKit only.
- No run checked the OTP variants, with or without the skill's words on it. That gap is still open.
