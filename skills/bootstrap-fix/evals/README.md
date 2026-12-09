# bootstrap-fix evals

Each case is an issue the team fixed, frozen as it was just before the fix PR opened: the issue and
its earlier comments, the items it references, and the repository tree before the fix.
`snapshots.tsv` pins them, `extras.toml` lists what a snapshot holds beyond the issue, and
`scripts/bootstrap-issue-snapshot.py` builds each snapshot. `scripts/eval-run.py` sets up a round
from both (see `docs/evals/README.md`). The graders describe what the merged fix did and what a good
fix PR holds; a different fix that works as well can pass, and the graders say so where the issue's
own suggestion differs from the merged fix.

A case whose answer hangs on the history (where a class came from, which releases shipped it) also
gets `history.git`: a bare clone of the repository cut at the base commit, with the tags it reaches.
A case with an open PR to compare gets its thread as `github/pr-<n>.md` and its commits as
`later/pr-<n>.patch` (`git format-patch`, so the author's identity is there). The run gets `later/`
only from a script that checks its own fix is committed: a diff listed with the issue gets read first.
