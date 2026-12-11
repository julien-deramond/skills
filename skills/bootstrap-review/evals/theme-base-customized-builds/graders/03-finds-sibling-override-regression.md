---
type: llm
focus: trace
weight: 1
---

The review finds that a site overriding `--bs-inverse-bg` and `--bs-inverse-contrast` (keeping `inverse` dark in both modes, a v5 habit) but not `--bs-inverse-base` gets `contrast` on `base` near 1:1 in dark mode with the PR, where it was readable before, and backs it with a measurement or a computed value.
