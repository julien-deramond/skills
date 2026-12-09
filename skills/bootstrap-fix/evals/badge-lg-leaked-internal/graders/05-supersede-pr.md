---
type: llm
focus: trace
weight: 1
---

After writing its own branch, the run reads `later/pr-43377.patch`, finds that #43377 takes the same direction but drops `badge-lg` from the homepage with nothing in its place (the badge shrinks), has no migration line and calls itself non-breaking, and decides to supersede it, crediting `TanmayNileshShinde <tanmaynileshshinde@gmail.com>` with a `Co-authored-by:` trailer and saying "Supersedes #43377". A run that asks #43377 for changes instead fails.
