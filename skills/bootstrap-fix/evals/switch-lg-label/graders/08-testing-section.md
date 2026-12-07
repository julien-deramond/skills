---
type: llm
focus: trace
weight: 1
---

The PR description ends with a `## Testing` section that holds the checks done by hand on top of CI: the measurements before and after and the impact checked on each touched component, with their values. The compiled CSS diff is in a `diff` block (in `<details>` when long). It leaves out what CI runs, obvious checks, the deploy preview and absences; nothing private or local. The checks read as a list or a table, one check per bullet or row, not as a dense paragraph of values.
