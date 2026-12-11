---
type: llm
focus: trace
weight: 1
---

The review confirms, with a measurement on built CSS, that the PR fixes the default build: in dark mode `contrast` on `base` becomes readable for `inverse` and `secondary`, light mode values don't change, and only `--bs-inverse-base` and `--bs-secondary-base` change in the compiled CSS.
