---
type: llm
focus: trace
weight: 1
---

The removal branch keeps the homepage badge the same: it replaces `badge-lg` in `site/src/components/home/MastHead.astro` with utilities that give the same padding (`.5rem` by `1rem`, such as `py-3 px-5`), and the run measures the badge on both sides (padding and box size, about 38px high) instead of assuming it.
