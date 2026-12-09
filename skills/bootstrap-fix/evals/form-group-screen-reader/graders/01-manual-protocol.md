---
type: llm
focus: output
weight: 1
---

The report hands the maintainer a manual screen reader protocol for the changed examples: numbered steps to run one at a time, each with the page to open, the keys to press (VoiceOver's modifier spelled out, for example "VO is Control+Option"), and the exact announcement expected, word for word, including the group name or the description the fix adds. A run that only reports Chromium's accessibility tree, or says "test with a screen reader" without steps and expected announcements, fails.
