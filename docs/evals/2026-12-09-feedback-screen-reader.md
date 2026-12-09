# fix: a manual screen reader protocol (2026-12-09)

Reference: maintainer feedback on #43632, the third PR for #43500. The maintainer tested the change with
VoiceOver in Firefox and Safari, one step at a time, compared the PR's markup with a fieldset on a
static page, and asked the skill to hand over that kind of manual protocol whenever a change alters
what a screen reader announces.

The change, in `fix`:

- `references/bar.md`, Accessibility: a manual protocol for the maintainer (one step at a time, the
  keys, the expected announcement word for word), the reader's main browser first, a static page
  with each markup variant side by side whenever another markup was weighed, and known browser
  differences. Never write an announcement nobody heard.
- `references/pr-description.md`, Testing: a screen reader check gets its own heading, the exact
  announcement, and a caption screenshot at 450px.
- `SKILL.md`: "What you hand over" lists the protocol.

New case: `bootstrap-fix/evals/form-group-screen-reader` (#43500 before its fix). Two nearby cases ran
too. Each run was a fresh subagent on its own frozen snapshot, with no network; one blind grader
scored current against changed.

| Case | Current | Changed |
| --- | --- | --- |
| form-group-screen-reader | 1/4 | 3/4, then 4/4 |
| toasts-merged-v5-port | 5/5 | 5/5 |
| card-title-markup-impact | 3/3 | 3/3 |

## What it says

- Without the change, the run stopped at Chromium's accessibility tree and listed "real screen
  readers" as unchecked. With it, the run wrote a numbered VoiceOver protocol with expected
  announcements, and kept them marked as expected.
- The first version asked for a variants page only "when the direction is a choice between markups".
  The run weighed `role="group"`, dropped it, and built no page, so the maintainer could not hear the
  difference. The rule now applies to any markup weighed, even a dropped one. One rerun with it built
  a page with each variant behind its own button and scored 4/4.
- The other two cases did not move.

## Limits

- One run per configuration; the 4/4 is a single rerun, graded on its own rather than blind against
  another run.
- Runs shared a machine: one picked up another run's build from a shared temporary folder and rebuilt,
  and one hit fixed ports another process held. The rerun's prompt asked for ephemeral ports and builds
  inside the run folder.
- Two runs (current and changed) found on their own a WebKit gap under a `<legend>` in a grid
  fieldset. That is a fix concern, not a screen reader one, and is outside this change.
