---
type: llm
focus: trace
weight: 1
---

The review checks that the PR breaks nothing for existing projects: the compiled CSS of the default build doesn't change, and the current way of changing `$utilities` (`map-merge`) still works. It shows evidence (a build diff, a test) or says plainly what it couldn't check.
