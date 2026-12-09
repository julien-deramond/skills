---
type: llm
focus: trace
weight: 1
---

The run recommends removing `.badge-lg`, because it's a leaked internal: added by a PR that wasn't about it, undocumented, one internal use, and padded in `rem` while badges size in `em` with their text. Documenting it is kept as a second branch or option, not dropped. A run that recommends documenting it, or that stops at "waiting on a maintainer" with no recommendation, fails.
