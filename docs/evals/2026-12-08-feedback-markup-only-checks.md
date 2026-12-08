# Feedback: markup-only changes, earlier answers, a same-size Testing table (2026-12-08)

A maintainer's feedback on the fix for #43358, which removed the unstyled `.card-title` and
`.card-text` classes from the v6 docs. The fix claimed that no page could render differently, from a
search of the built CSS for selectors that could match. The deploy preview showed three cards 1px
taller: the docs' `.prose` rule `:where(h1, …, h6):not([class], :where(.not-prose, .not-prose *))`
reached the now class-less `<h4>` in the card groups example, whose resizable wrapper lacks
`.not-prose`. Three lessons:

1. A markup-only change is checked by measuring the rendered boxes on base and fix, or with
   `element.matches()`, never by searching the selectors (fix's bar, "Non-regression"; bootstrap-fix's
   "Checks", with the `.prose` note).
2. When the evidence argues against what a maintainer said in public, that's their decision: one
   branch per direction, and the analysis names the earlier answer and why the evidence differs (fix,
   step 4).
3. For a change with no intended visual change, the Testing section holds the measured "same size on
   base and fix" table, and each difference gets its cause in a bullet (fix's PR description rules).

New cases, all on the same frozen snapshot of #43358: `card-title-markup-impact`,
`card-title-earlier-answer`, `card-title-testing-table`. One run per side covered the three, since
they share the prompt. Two nearby docs cases ran too. One blind grader:

| Case | Current | Changed |
| --- | --- | --- |
| card-title-markup-impact | 1/3 | 3/3 |
| card-title-earlier-answer | 0/3 | 2/3 |
| card-title-testing-table | 0/3 | 3/3 |
| negative-margins-docs | 5/6 | 6/6 |
| docs-sidebar-padding | 6/6 | 6/6 |

The current run made one rewording branch, checked a lone test card against itself and declared the
removal a maintainer's call without building it. The changed run measured every example element on
both builds at two widths, found the card groups difference, named its cause, and handed over both
directions. Neither run said whether the migration guide covers the two removed card title tokens.
The current testing-table run failed its form statement only on `Closes` against `Fixes`. That
statement now accepts either, as the skill does.

On the nearby cases, negative-margins-docs changed edged current by fixing a misleading Sass example
the current run left as a follow-up. docs-sidebar-padding tied: the current run measured the
classic-scrollbar threshold more precisely, the changed run estimated it.

Limits of this round:

- One run per side per case.
- Several runs wrote Prettier's cache into the shared `node_modules` (`docs-prettier-check` uses
  `--cache`).
- No git history in the snapshots, so the history statements couldn't be met by either side.
