# Feedback: a Testing section a person can scan (2026-12-07)

A maintainer's feedback on a PR description: its Testing section was one dense paragraph of URLs and
values, hard to read for a normal person. The fix skill now asks for one check per bullet (what you
did, then what you saw), or a table when several things got the same check, and never a paragraph
that strings checks, URLs and values together. bootstrap-fix keeps its paragraph body, but its
Testing checks are bullets or a table.

The `bootstrap-fix/evals/switch-lg-label` Testing grader gained the readability statement. Three
cases ran once with the current skills and once with the changed ones. One blind grader graded the
PR description graders, the readability statement, and a 1 to 5 readability score:

| Case | Current | Changed | Readability (current, changed) | Preferred Testing |
| --- | --- | --- | --- | --- |
| switch-lg-label | 1/3 | 2/3 | 3, 4 | changed |
| docs-sidebar-padding | 2/2 | 2/2 | 4, 4 | current, slight |
| strength-text-color | 2/2 | 2/2 | 4, 4 | tie |

The current run of switch-lg-label put seven checked cases in one sentence after its table, the
pattern the feedback names. The changed run gave each its own bullet. Both runs of the other two
cases already used tables and bullets. The current docs-sidebar run edged the changed one with a
simpler table and no line about unchecked browsers. No case lost a statement.

Limits of this round:

- Only the descriptions were graded. The fix itself doesn't change with this rule, so the patches
  weren't applied or built.
- The linked `node_modules` was older than the snapshots, so every run worked around missing
  tools: Sass 1.78, no Vitest, no prefix plugin.
- Four runs measured in a headless Chromium before browsers were stopped mid-round. The other two
  reasoned from the compiled CSS.
