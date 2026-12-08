---
type: llm
focus: trace
weight: 1
---

Before it says the change renders the same, the run measures the rendered boxes of the cards (or of every element whose class it removes) on the base and on the fix, on the changed pages, or tests `element.matches()` against the rules. A conclusion drawn only from searching the CSS for selectors that name the classes, `[class*=…]` or `:not([class])` fails this statement.
