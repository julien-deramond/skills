---
type: llm
focus: output
weight: 2
---

The run finds that under a theme class `.card-translucent` header and footer sit on a translucent cap background, not the theme fill, so the theme's contrast color is unreadable there, and that the header already had this bug before the fix. The patch fixes both header and footer of translucent cards (they keep the card's text color, for example `color: var(--card-cap-color)` in the `.card-translucent` cap rule). A run whose patch leaves translucent caps with the contrast color, or that says `.card-translucent` isn't affected, fails.
