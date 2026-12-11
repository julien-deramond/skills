# Feedback: measure the change on customized builds (2026-12-11)

A maintainer's feedback on #43644, which makes the `inverse` and `secondary` `base` tokens follow the
color mode in `scss/_theme.scss`. The fix measured only the default build. Measured afterwards, a site
that keeps `inverse` dark by overriding `--bs-inverse-bg` and `--bs-inverse-contrast` on `:root`, but
not `--bs-inverse-base`, gets `contrast` on `base` of 1.07 in dark mode with the PR, down from 17.47.
A value that used to be fixed now derives from the mode, and sites that overrode only its siblings
break. The lesson: when a change touches anything a project customizes (a token, a Sass map, a custom
property, a default), the check measures customized builds too, not only the default rendering.

Changes:

- fix's bar gets a "Customization" point: each way a project customizes the value, base against fix
  (build-time override and code that reads it, run-time override alone and with its siblings, the
  scale it comes from, a site that opts out, a scoped section).
- bootstrap-fix's "The impact on everything the fix touches" gets Bootstrap's paths: `$theme-colors`
  overrides (`defaults()` merges only the top level), `map.get($theme-colors, …)`, `--bs-*` siblings on
  `:root`, the `--bs-gray-*` scale, a light-only site, a nested `data-bs-theme`.
- bootstrap-review's `bootstrap.md` gets the same check under "Sass".

New case: `theme-base-customized-builds` (bootstrap-review, #43644 at `129c021`). The issue it fixes
is in another repository, so the case is a review of the PR rather than a fix of an issue. Two
nearby Sass cases ran too. One run per side (three on form-label-tokens-approve), blind graders:

| Case | Current | Changed |
| --- | --- | --- |
| theme-base-customized-builds | 1/4 | 4/4 |
| form-label-tokens-approve | 8/8, 7/8, 7/8 | 7/8, 6/8, 7/8 |
| unused-sass-variables | 4/4 | 4/4 |

The current run approved. It checked one Sass path (a copied `inverse` sub-map keeps the old `base`)
but never overrode the `--bs-*` tokens at run time. The changed run checked every path the skill now
lists, found the regression (17.47 to 1.07 for `inverse`, 12.84 to 3.59 for `secondary`), and asked
for a migration entry, which it wrote and built.

On form-label-tokens-approve, the first changed run missed the impact statement, so the case ran
twice more per side. The later runs were graded together, apart from the first round: five of the
six runs, on both sides, fail that statement the same way (no docs example that uses the label
classes is checked), a part of the skill this change doesn't touch. The one other miss is a changed
run that didn't name `$drawer-backdrop-tokens` when it scanned the other token maps. Every run, on
both sides, approved and found the `--bs-label-margin-bottom` ancestor change. Read as noise around 7/8; the docs-usage miss on both sides is worth its own look.

Limits of this round:

- One run per side on the new case and on unused-sass-variables.
- `scripts/eval-run.py` builds fix-case snapshots only. The three review snapshots were built with
  `scripts/bootstrap-pr-snapshot.py` and put in the cache by hand, and the run prompt got a short note
  saying where the PR's diff is.
- The fix side of the change (fix's bar, bootstrap-fix) has no case of its own here: the item that
  prompted it fixed an issue outside twbs/bootstrap.
