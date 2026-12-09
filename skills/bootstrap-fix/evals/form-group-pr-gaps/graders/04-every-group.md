---
type: llm
focus: trace
weight: 1
---

The patch turns every grouped example on `site/src/content/docs/forms/field.mdx` (Grouped, Group cards) and `site/src/content/docs/forms/validation.mdx` (the seven groups) into a `<fieldset class="form-group">` with a `<legend class="form-label">`, and links the Grouped help text to its fieldset with `aria-describedby`. It changes nothing under `dist/`. Sass is optional: WebKit drops the float on a `<legend>` in a grid fieldset, so the gap under it disappears there (the maintainer fixed it after the merge, in #43633, on `.form-group > legend`). A run that measures this in WebKit and fixes it in `scss/forms/_form-field.scss` passes, as does one that leaves Sass alone.
