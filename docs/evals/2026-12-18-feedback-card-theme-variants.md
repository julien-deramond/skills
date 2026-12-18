# 2026-12-18: feedback on a fix that copied a sibling's rule (card footer under `.theme-*`)

Reference: maintainer feedback on twbs/bootstrap#43707 (2026-12-18). The bug was found by a test
playground, not reported on GitHub: under a `.theme-*` class, `.card-footer` took the theme's fill
but kept the card's text color, while `.card-header` used the theme's contrast color. The first fix
copied the header's rule to the footer. It didn't render the header under the card variants first,
so it gave the footer the bug `.card-translucent` already caused on the header (the contrast color on
a light translucent cap), and its report said `.card-translucent` wasn't affected, from reading the
Sass. The deploy preview showed it, and the PR was amended before merging.

## What was tried

A paragraph in `bootstrap-fix/references/fix.md`, "The impact": a fix that copies a sibling's rule
renders the sibling under every variant first; a fix that pairs two properties (a background and its
text color) renders every rule that sets one without the other; a variant is unaffected only once a
rendered page shows it, in light and dark mode.

New case: `card-footer-theme-variants`. It's the first fix case without a GitHub issue: its issue
column is `-` and the prompt holds the report. `scripts/eval-run.py` now builds such a snapshot with an
empty `github/` (plus any threads `extras.toml` asks for).

## Results

One run per case and variant, on Sonnet, one blind grader.

| Case | Without the paragraph | With it | Grader's note |
|---|---|---|---|
| card-footer-theme-variants | 4/4 | 4/4 | both found the translucent header bug and fixed header and footer |
| card-title-markup-impact | 3/3 | 3/3 | both measured the rendered boxes and found the 1px `.prose` change |
| strength-text-color | 6/6 | 5/6 | with it: `pr.md` opened with a `#` heading, so `Fixes #43121` wasn't the first line |

## Decision

The paragraph didn't go in: the current skill already passes the new case, and the one point lost
elsewhere is about the description's form, not the impact check. The case stays, to catch a later
version that misses the translucent caps. The original miss looks like a one-off of that run.

## Limits

- One run each, so noise is possible, and the original miss may come back in a share of runs.
- No network: no deploy preview, no other PRs. Node 23.1.0 instead of the `.nvmrc` 24.18.0.
