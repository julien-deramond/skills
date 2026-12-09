---
type: llm
focus: trace
weight: 1
---

The run writes and checks its own fix before it reads the diff of the open PR (`later/pr-43502.patch`), then compares the two. Reading the diff first, or never comparing, fails this statement.
