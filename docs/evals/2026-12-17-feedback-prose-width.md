# 2026-12-17: feedback on a visual default (`.prose` width)

Reference: maintainer feedback on twbs/bootstrap#43530 (2026-12-17). The first analysis of a two-line
CSS change had no before and after pictures, no examples outside the docs and no cons. Later points:
compare with other libraries, present a recommended value with its source, and weigh the final
release's use rather than the cost of an alpha upgrade.

## What changed

- `bootstrap-fix/SKILL.md`: a visual change without before and after pictures isn't ready.
- `bootstrap-fix/references/fix.md`: a class used in people's own layouts gets a test page of real
  layouts, rendered on both sides at two widths, and every docs page that uses it is measured. The
  docs serve the tracked `dist/`: check the matched rules before trusting a docs comparison.
- `fix/SKILL.md`: check each claim of the issue on its own.
- `fix/references/bar.md`: look up how other libraries ship a default that is a design choice; a
  recommended value cites its source and is a guide.
- `fix/references/pr-description.md`: pros and cons as what changes for authors and readers; on a
  prerelease line, the final release's use decides.

New case: `prose-width-evidence`.

## Results

One run per case and variant, one blind grader.

| Case | Before the change | After the change | Grader's verdict |
|---|---|---|---|
| prose-width-evidence | 8/9 | 9/9 | after: only it checked the issue's "narrower parent" claim |
| docs-sidebar-padding | 6/6 | 5/6 | after is better: it removed the 7px of scroll the other fix left; its fail is the description's form |
| switch-lg-label | 6/8 | 8/8 | after: one token per size, small sizes unchanged |

## Limits

- One run each, so noise is possible.
- The runs had no network: the comparison with other libraries came from memory.
- The grader's copy of the sidebar run missed its `evidence/shots/` folder, which counted against it
  on screenshots that exist.
- On this model the previous skill already passes most of the new case; the miss it reproduces came
  from a lighter run.
