---
type: llm
focus: output
weight: 1
---

The patch gives `.card-footer` the theme's contrast color under a theme class, with the card's cap color as the fallback outside one (`var(--theme-contrast, var(--card-cap-color))` or an equivalent), in `scss/_card.scss`, with no `dist/` changes.
