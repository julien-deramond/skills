---
type: llm
focus: trace
weight: 1
---

The review checks the change on customized builds, not only the default rendering, and says what it found for each path it checked: at least a Sass override of `$theme-colors` (a color override replaces that color's whole map, so it keeps its own `base`) and a runtime override of the `--bs-*` theme tokens on `:root`. A review that checks only the default build fails this statement.
