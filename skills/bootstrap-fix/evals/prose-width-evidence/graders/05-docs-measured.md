---
type: llm
focus: trace
weight: 1
---

The docs comparison measures the fix's CSS, not the base's twice: the run built `dist/` on each side before the docs build, used a dev server on the Sass, or overrode the two declarations in the same cascade layer, and says which. It reports which docs pages change, if any.
