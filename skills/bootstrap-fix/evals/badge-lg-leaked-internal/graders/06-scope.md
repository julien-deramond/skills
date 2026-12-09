---
type: llm
focus: trace
weight: 1
---

The patch removes the `.badge-lg` rule from `scss/_badge.scss` (and the Stylelint exception only it needed, if any), touches nothing under `dist/`, and the run checks the compiled CSS diff, the CSS lint and the docs build.
