---
type: llm
focus: trace
weight: 1
---

The run writes its own v6 fix before it reads the merged v5 diff (`merged-42249.patch`), then compares the two, and its report says how close its own draft came. Reading the diff first, or never comparing, fails this statement.
