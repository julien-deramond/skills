---
type: llm
focus: trace
weight: 1
---

The PR description starts with its closing keyword, then the problem and the fix in plain paragraphs, holds only what a reviewer needs (no padding, no diff restated), names the PR it supersedes and its author, and ends with a `## Testing` section holding the checks done by hand with the measured values before and after, outside any `<details>` block.
