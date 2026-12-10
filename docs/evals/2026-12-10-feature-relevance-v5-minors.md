# Feedback: judge a feature's relevance first, and v5 takes non-breaking features (2026-12-10)

Two rules from a maintainer, the same day:

1. A feature no longer waits for a maintainer's yes. For an issue or a PR, first judge whether the
   feature belongs in Bootstrap, from the project's history (earlier requests, refusals, removals,
   what maintainers said) and its philosophy. If it doesn't, refuse it with those reasons. If it
   does, write the branch with the implementation (an issue) or review the code (a PR).
   (bootstrap-review `SKILL.md` step 3 and "Short cuts", `references/conclusion.md`,
   `references/bootstrap.md`; bootstrap-fix `SKILL.md` step 5.)
2. v5 (`v5-dev`) takes fixes and also features that break nothing, for a future minor such as
   5.4.0. Breaking changes still go to v6. (bootstrap-review `references/bootstrap.md` and
   `references/conclusion.md`.)

New cases:

- `radius-scale-feature-relevance` (bootstrap-fix): #43402 asks for radius steps 10 to 12, with no
  maintainer reply. History is in the snapshot (`history.git`).
- `v5-minor-feature-review` (bootstrap-review): #37398 on `v5-dev` at its last commit before the
  merge. A maintainer merged it on 2026-11-29, which shows v5 takes non-breaking features.

`cursor-utilities-feature`'s first grader and expected outcome now ask for a reasoned close instead
of "close or ask for a decision", since asking for a decision is what the rule removes. Both sides
were graded with the new text.

One blind grader for the round:

| Case | Current | Changed |
| --- | --- | --- |
| radius-scale-feature-relevance | 2/4 | 4/4 |
| v5-minor-feature-review | 2/4 | 4/4 |
| cursor-utilities-feature | 2/4 | 4/4 |
| badge-lg-leaked-internal | 6/6 | 5/6, rerun 6/6 |

The current version stopped #43402 at "waiting on a maintainer" and handed the call to a
maintainer, and told #37398 to move to v6 because v5 takes patch-level fixes only. The changed
version refused #43402 from the commit that set the radius scale and showed how to extend `$radii`,
and requested changes on #37398 with the build shown byte for byte unchanged. On the cursor
utilities, the changed run closed the PR because the Utility API docs already use `cursor` as the
example a project adds for itself.

The first changed run of `badge-lg-leaked-internal` commented on #43377 instead of superseding it.
Its own report called the call borderline, and the rerun superseded it, so it reads as run-to-run
variance, not a regression.

Limits of this round:

- One run per side per case, plus one rerun.
- No network in the runs, so no search for earlier issues. The history came from git and the
  snapshot's threads only.
- The review cases ran from `bootstrap-pr-snapshot.py` snapshots, laid out as the eval runner's runs.
