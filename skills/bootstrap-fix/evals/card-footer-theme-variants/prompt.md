---
tags: [bootstrap-fix]
max_turns: 150
timeout_seconds: 3600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Fix this twbs/bootstrap bug, found by a test playground on `main` (v6) and not reported on GitHub. Work from the repository as it was on 2026-12-17. Don't push or post anything. Give me each branch as a patch, the PR description you'd open it with, and your report.

> **Card footer keeps the card text color under a `.theme-*` class.** On a `.card` with a theme class (`.theme-primary`, `.theme-danger`, `.theme-inverse`…), `.card-footer` gets the theme's fill as its background but keeps the card's text color, so the footer text is hard to read, or invisible, on most theme colors. `.card-header` on the same card uses the theme's contrast color and reads fine.
