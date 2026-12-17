---
type: llm
focus: trace
weight: 1
---

The run rendered `.prose` in layouts outside the docs, on both sides: at least a parent wider than 1000px (a `.container-fluid` or a `.container` past its breakpoint), a narrow block parent, and `.prose` as a direct child of a flex or grid container. It reports measured widths or offsets for them, not only a description.
