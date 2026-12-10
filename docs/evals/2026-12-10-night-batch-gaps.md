# Three gaps from a night of re-analysis runs (2026-12-10)

Re-analysis runs of 189 open Bootstrap items (issues, docs issues and pull requests, run in parallel
worktrees of one clone) kept hitting the same three gaps. This change closes them with the smallest
edits:

1. **`git stash` in a shared clone.** Every worktree of a clone shares one stash list, so a run that
   stashed its work to build the base side could pop another run's work. Nothing in the skills
   mentioned it. Now `bootstrap-fix/references/fix.md` opens "Checks" with: never stash, build the
   base in a second worktree or read it with `git show origin/<base>:<path>`, and set work aside as a
   commit on a throwaway branch. `fix/references/bar.md` "Non-regression" gets the generic line.
2. **v6 build traps.** Checked against `main` at `2f27614cca` (2026-12-09):
   - `css-compile` writes `dist/css/` without the `--bs-` prefix, which `css-prefix-main` adds
     (`build/postcss.config.mjs`). The Sass check told runs to diff `css-compile` output, so the
     diff showed neither what ships nor what a page reads. It now says `npm run css` on both sides.
   - `build/rolldown.config.mjs` outputs `format: 'esm'`, and `dist/js/bootstrap.bundle.js` ends
     with `export { … }`. A probe page with a plain `<script>`, or over `file://`, loads no
     Bootstrap and shows only a console error. `js-compile` doesn't rebuild the `.min` files
     (`js-build` runs `js-minify` after it).
   - `docs-build` copies the tracked `dist/` into the site (`site/src/libs/astro.ts`,
     `copyBootstrap()`) and production pages load the `.min` files (`site/src/libs/bootstrap.ts`),
     so the docs show the base's Bootstrap until `dist/` is built.
   - The runs blamed SRI hashes on v6 too. That's no longer true: #42961 (2026-09-28) removed
     `integrity` from the docs' own Bootstrap on `main`. `v5-dev` still adds the `config.yml` hashes
     in production, which blocks a locally built `dist/`. The edit says `v5-dev`.
   - The built `_site` uses absolute links, so it's served from its root (`docs-serve-only`).

   These go in `bootstrap-fix/references/fix.md` "Checks", with one short line in
   `bootstrap-review/references/bootstrap.md` "The build and `dist/`" for reviews.
3. **A re-run of an item analysed before.** `bootstrap-review/references/conclusion.md` "An earlier
   conclusion" said to do the work again and compare, but not where to start. Runs redid unchanged
   work, missed what had landed on the base since, didn't know whether their own earlier branch
   counted as "another PR", and compared numbers taken with different browser engines. The section
   now says: list what landed on the base on the touched files and redo what it can move (budgets
   too); when neither the head nor those files moved, re-run the probes and tests and carry the rest
   over; our own branch is ours to rebase and check in full, keeping its trailers; record engine
   versions with every measurement.

`metadata.version` is 2026.12.10 in fix, bootstrap-fix and bootstrap-review.

## Regression check

No new case: these are process gaps that a frozen single-commit snapshot can't reproduce (no shared
stash, no earlier run). Three existing bootstrap-fix cases closest to the edited text ran once with
`main` (290b798) and once with this branch, set up with `scripts/eval-run.py` (own run folder, port
0 on 127.0.0.1, own PIDs, Astro cache cleared, no network, headless Playwright, no stash). One blind
grader per round:

| Case | `main` | Branch |
| --- | --- | --- |
| temporal-input-indicator | 6/6 | 6/6 |
| card-title-markup-impact | 3/3 | 3/3 |
| toasts-merged-v5-port | 5/5 | 4/5, rerun 4/5 |

The toasts runs made byte-identical patches. The branch lost `05-screenshots` both times for the
same reason: at a narrow width the docs' floating "On this page" button covers the new callout (the
first run also skipped the second changed section). The rule that covers it, make the page's sticky
and fixed elements static before a shot, sits in "Screenshots", which this change doesn't touch;
the `main` run happened to get it right once. That's a gap in the screenshot rule, not a regression
from these edits, so they stay. A follow-up should name the floating table of contents in that rule.

One sign the build edits help: the `main` run of temporal-input-indicator first took identical
before and after docs shots, because the docs served the tracked `dist/`, and its notes asked for
this exact line. The branch run built with `npm run css` from the start.

Limits:

- One run per side (two for the branch on toasts), so a one-statement difference is within noise.
- None of the three cases exercises a re-run, a shared clone or `v5-dev` docs, so gaps 1 and 3 are
  checked for harm here, not for benefit.

## Toasts rerun

To settle whether the lost `05-screenshots` was noise, toasts-merged-v5-port ran 3 more times per
side, set up the same way (`scripts/eval-run.py`, own run folder, port 0, own PIDs, Astro cache
cleared, no network, headless Playwright, no stash). One blind grader scored the six new runs
together, with a hidden mapping. Runs 1 and 2 keep their earlier grades (`main` ran once there, so
it has 4 runs, the branch 5):

| Run | `main` | Branch |
| --- | --- | --- |
| 1 | 5/5 | 4/5 (`05`) |
| 2 | – | 4/5 (`05`) |
| 3 | 4/5 (`01`) | 5/5 |
| 4 | 4/5 (`01`) | 4/5 (`01`) |
| 5 | 5/5 | 4/5 (`01`) |
| Total | 18/20 | 21/25 |

All six new runs made byte-identical patches and all passed `05-screenshots`, so the branch's two
earlier misses don't repeat. The only new failures are `01-own-fix-first`, two per side: those runs
printed the merged patch with the issue before drafting, because the case's `github/` folder holds
it next to the thread. That is noise, not a regression. The floating "On this page" button still
covered the callout in one branch run's 375 px shot; the grader passed it because the statement
names only the sticky navbar, so the follow-up on the screenshot rule stands.
