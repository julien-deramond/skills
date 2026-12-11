# Feedback: list and check the docs usages (2026-12-11)

The round of 2026-12-11 (`2026-12-11-feedback-customization.md`) showed an older miss on
form-label-tokens-approve (#43233): grader 08 asks the review to check the change in the docs
pages and examples that use the touched classes. Five of six runs failed it, with the skill at
`36b2351` and with the one before. Each measured `.form-label` and `.col-form-label` with its sizes
on a probe, but none listed the docs usages, and most wrote "docs build: not checked (no docs file
changed)".

Why it was missed: the rule was already there, as two words in a list in `SKILL.md` step 6 ("all
its states, sizes, variants, docs usages and odd cases") and in `conclusion.md`, with no way to
find them. Runs read "docs" as the docs files the PR changes. For #43233 the two classes appear in
23 files under `site/src/` (the forms pages, the checkout and cheatsheet examples, playgrounds).

Change: one sentence after that list in `SKILL.md` step 6. Docs usages are the pages and examples
that use what the change touches, not the docs files the PR changes: grep `site/src/` (`site/content/`
and `site/layouts/` on v5) for each class, variable and token the diff changes, list them in the
report, and look at or measure the ones the change can move on a build of both sides.

Two runs per side on form-label-tokens-approve, one on two nearby cases, blind graders:

| Case | Current | Changed |
| --- | --- | --- |
| form-label-tokens-approve | 7/8, 6/8 | 8/8, 8/8 |
| is-selector-link-regressions | 5/5 | 5/5 |
| radio-switch-radius-approve | 5/5 | 5/5 |

On form-label-tokens-approve, both changed runs listed the pages (18 and 21) and measured every
label on them on both builds (166 and 350 labels, identical); both current runs measured a probe
only and left the docs out. The other current miss (06) is review notes that embed local
screenshot files, seen on both sides in the earlier round. The changed is-selector run also listed
the docs usages of the classes that lose to the new link rule (about 1,160 anchors on 50 pages);
the case's statements don't ask for that, so both sides pass.

Limits of this round:

- Two runs per side on the target case, one on the others.
- `scripts/eval-run.py` built fix-case snapshots only when this round ran (review cases came in
  `63d5b78`, during it). The two new review snapshots were built
  with `scripts/bootstrap-pr-snapshot.py` and seeded in the cache with the `pin.json` that `pin()`
  computes; the run prompt got the short note on where the PR's diff is.
- The v5 snapshots have no Playwright in `node_modules`, so neither side rendered there: the
  is-selector and radio-switch findings come from the compiled CSS on both sides.
- One changed run ran bundlewatch, which may have tried to reach its service despite the no-network
  rule; its sizes are computed locally.
