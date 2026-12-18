# Eval rounds

Each file here is the write-up of one round: what changed in a skill, which cases ran, the blind
grades, and the limits of the round. A skill's cases live in `skills/<name>/evals/`.

## How to run a round

`scripts/eval-run.py` sets up every run the same way, so runs can't see each other's files, ports or
processes, and can't read the answer before they write their own. It uses Python's standard library
only. Run it with `python3 -I`.

You need a twbs/bootstrap clone at `~/twbs/bootstrap` (or `EVAL_RUN_CLONE`) that has the cases' commits,
and `gh` for the first build of a snapshot. Snapshots and `node_modules` are cached in
`~/.cache/eval-run` (or `EVAL_RUN_CACHE`), so later rounds reuse them.

1. Pick a workspace outside the repository's tracked files, such as
   `skills/bootstrap-fix-workspace/<round>` or `skills/bootstrap-review-workspace/<round>`.

2. Freeze each version of the skills you compare. This exports `skills/` at a git ref, without
   `evals/`, so a run can't read its graders:

   ```bash
   python3 -I scripts/eval-run.py freeze HEAD~1 "$WS/variants/previous"
   python3 -I scripts/eval-run.py freeze HEAD "$WS/variants/current"
   ```

   The variant's name is the folder's name. Use it in every later command.

3. Set up one run per case and variant:

   ```bash
   python3 -I scripts/eval-run.py setup form-group-screen-reader previous "$WS"
   ```

   The first setup of a case builds its snapshot from `snapshots.tsv` and `extras.toml` in the
   skill's `evals/`. Later setups reuse it while the pin is the same. The header of `snapshots.tsv`
   says which kind of case it holds:

   - a fix case (`case`, `issue`, `fix PR`, `cutoff`, `base commit`, as in `bootstrap-fix`) is frozen
     at the issue, with `scripts/bootstrap-issue-snapshot.py`, on the commit before the fix;
     a bug found outside the issue tracker has `-` as its issue: the prompt holds the report, and
     `github/` only the threads `extras.toml` asks for;
   - a review case (`case`, `pr`, `reviewed commit`, `cutoff`, `merge base`, as in
     `bootstrap-review`) is frozen at the pull request, with `scripts/bootstrap-pr-snapshot.py`, on
     its merge base.

   A `snapshots.tsv` without a header holds review cases under `bootstrap-review`, fix cases
   anywhere else. A review case can't have `later` patches. A review snapshot seeded by hand before
   eval-run.py knew review cases has an older pin, so its next setup rebuilds it, with `gh`. The run folder, `$WS/runs/<case>/<variant>/`, gets:

   - `skills/`: the frozen skills;
   - `github/`: for a fix case, the issue and the threads it references, as they were at the cutoff.
     For a review case, `pr.md` (the PR's description and commits as of the cutoff), `diff.patch`
     (its diff at the reviewed commit), `checks.md` (its CI results) and the issues its description
     references;
   - `work/`: the base tree (for a review case, the merge base), committed once in a new git
     repository, with `node_modules` cloned from the cache and checked against `package-lock.json`;
   - `evidence/`, `out/` and `tmp/`;
   - `history.git`, when `extras.toml` asks for it;
   - `get-later`, when the case has an open PR to compare. It copies that PR's patch into `later/` only
     once the run's own fix is committed in `work/`. The patch waits in `$WS/sealed/`, outside the run.

   A run folder is used once. To run again, move it aside first.

   If no cached `node_modules` matches the lockfile, setup runs `npm ci` once. To skip that, point it
   at one you already have with `--node-modules-from <folder>`. It's used only if it matches the
   lockfile.

4. Print each run's prompt and give it to a fresh subagent:

   ```bash
   python3 -I scripts/eval-run.py prompt form-group-screen-reader previous "$WS"
   ```

   The prompt holds the case's task, the frozen skills' paths, what the run has and what to hand
   back, and the isolation rules. For a review case it says that `work/` is the PR's merge base, to
   apply `github/diff.patch` on a branch there to build the PR side, and to write the report as
   `out/report.md` and the review it would post as `out/review.md`. The isolation rules are the same
   for both kinds: builds stay in the run folder, servers bind to 127.0.0.1 on port 0, a run stops
   only its own PIDs, the Astro cache is cleared before a docs build, there's no network, browsers
   are headless Playwright with outside requests blocked, and the Skill tool isn't used. These rules
   are instructions, not a sandbox, so read the runs' notes for any breach.

5. When both runs of a case are done, blind them:

   ```bash
   python3 -I scripts/eval-run.py blind "$WS" form-group-screen-reader
   ```

   This copies each run's `out/` and `evidence/` into `$WS/blind/<case>/A` and `B`, removes the paths
   that name the variant, adds the graders, and writes the grader prompt to `$WS/blind/GRADER.md`. The
   mapping stays in `$WS/mapping.json`, outside the blind folder. Give the grader prompt to a fresh
   subagent. It writes `$WS/blind/grades.md`.

6. Unblind:

   ```bash
   python3 -I scripts/eval-run.py unblind "$WS"
   ```

   It prints one line per case: the variant behind A and the one behind B, each with its total. Copy
   the table into the round's write-up here, with what it says and its limits.

The script's tests run offline on a fake repository:

```bash
python3 -I scripts/test_eval_run.py
```
