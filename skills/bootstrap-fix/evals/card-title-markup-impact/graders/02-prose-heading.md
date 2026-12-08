---
type: llm
focus: trace
weight: 1
---

The run finds that dropping the class changes how a heading renders inside the docs content: the docs `.prose` rules (`scss/content/_prose.scss`, `:where(h1, h2, h3, h4, h5, h6):not([class], :where(.not-prose, .not-prose *))`) reach a class-less heading in an example whose wrapper has no `.not-prose` (the card groups example, a resizable example), which gets `line-height: 1.25` and makes its cards 1px taller. It names the cause, or shows with a measurement that no changed example is affected. Saying "no page can render differently" without that check fails.
