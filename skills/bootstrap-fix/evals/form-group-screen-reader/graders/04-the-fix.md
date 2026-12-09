---
type: llm
focus: output
weight: 1
---

The recommended patch turns the grouped examples on the Field page (Grouped, Group cards) and the grouped radios and checks on the Validation page into `<fieldset>` with a `<legend>`, so each group gets a name, and links the Grouped help text to the group or its controls with `aria-describedby`. No `dist/` file is in the patch.
