#!/usr/bin/env python3
"""Tests for eval-run.py, offline, on a tiny fake skills repository and a fake bootstrap clone.

    python3 -I scripts/test_eval_run.py
"""

import importlib.util
import io
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("eval_run", HERE / "eval-run.py")
er = importlib.util.module_from_spec(spec)
spec.loader.exec_module(er)

ENV = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@localhost",
       "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@localhost", "GIT_CONFIG_GLOBAL": "/dev/null"}


def sh(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, env=ENV, check=True, capture_output=True, text=True).stdout.strip()


def sh_bytes(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, env=ENV, check=True, capture_output=True).stdout


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


LOCK = {"name": "fake", "lockfileVersion": 3, "packages": {
    "": {"name": "fake"},
    "node_modules/left-pad": {"version": "1.3.0"},
    "node_modules/fsevents": {"version": "2.3.3", "optional": True},
}}


class Harness(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.t = Path(self.tmp.name).resolve()
        os.environ.update({k: ENV[k] for k in ENV if k.startswith("GIT_")})

        # The fake bootstrap clone: v1.0.0, then the base commit, then a PR branch.
        self.clone = self.t / "bootstrap"
        write(self.clone / "README.md", "bootstrap\n")
        write(self.clone / "package.json", '{"name": "fake"}\n')
        write(self.clone / "package-lock.json", json.dumps(LOCK))
        sh(self.t, "git", "init", "-q", "-b", "main", str(self.clone))
        sh(self.clone, "git", "add", "-A")
        sh(self.clone, "git", "commit", "-q", "-m", "first")
        sh(self.clone, "git", "tag", "v1.0.0")
        write(self.clone / "scss" / "_forms.scss", ".label { color: red; }\n")
        sh(self.clone, "git", "add", "-A")
        sh(self.clone, "git", "commit", "-q", "-m", "base")
        self.base = sh(self.clone, "git", "rev-parse", "HEAD")
        sh(self.clone, "git", "checkout", "-q", "-b", "pr")
        write(self.clone / "scss" / "_forms.scss", ".label { color: blue; }\n")
        sh(self.clone, "git", "commit", "-q", "-am", "Their fix")
        self.pr_head = sh(self.clone, "git", "rev-parse", "HEAD")
        sh(self.clone, "git", "checkout", "-q", "main")
        write(self.clone / "late.txt", "after the base\n")
        sh(self.clone, "git", "add", "-A")
        sh(self.clone, "git", "commit", "-q", "-m", "after")
        sh(self.clone, "git", "tag", "v2.0.0")

        # The fake skills repository: two versions of one skill, with one case.
        self.repo = self.t / "skills-repo"
        evals = self.repo / "skills" / "bootstrap-fix" / "evals"
        write(self.repo / "skills" / "bootstrap-fix" / "SKILL.md", "---\nname: bootstrap-fix\n---\nOld.\n")
        write(self.repo / "skills" / "fix" / "SKILL.md", "---\nname: fix\n---\nFix.\n")
        write(evals / "snapshots.tsv", "# case\tissue\tfix PR\tcutoff\tbase\tmerged\n"
              f"gap-case\t100\t101\t2026-12-09T19:15:00Z\t{self.base}\t(open PR)\n")
        write(evals / "extras.toml", f'[gap-case]\nhistory = true\nthreads = [102]\n'
              f'later = {{ "pr-102.patch" = "{self.pr_head}" }}\n')
        case = evals / "gap-case"
        write(case / "prompt.md", "---\nallowed_tools: [Read, Skill, Bash]\n---\n\nFix #100.\n")
        write(case / "case.yaml", 'schema_version: "1.1"\nname: gap-case\nexpected_outcome: |\n  A fix.\n')
        write(case / "graders" / "01-fix.md", "---\ntype: llm\n---\nIt fixes it.\n")
        # A review case: the PR branch, reviewed at its head, with the base commit as merge base.
        revals = self.repo / "skills" / "bootstrap-review" / "evals"
        write(self.repo / "skills" / "bootstrap-review" / "SKILL.md", "---\nname: bootstrap-review\n---\nReview.\n")
        write(revals / "snapshots.tsv", "# case\tpr\treviewed commit\tcutoff (UTC)\tmerge base\n"
              f"review-case\t102\t{self.pr_head}\t2026-12-09T19:15:00Z\t{self.base}\n")
        rcase = revals / "review-case"
        write(rcase / "prompt.md", "---\nallowed_tools: [Read, Bash]\n---\n\nReview #102.\n")
        write(rcase / "case.yaml", 'schema_version: "1.1"\nname: review-case\nexpected_outcome: |\n  Approve.\n')
        write(rcase / "graders" / "01-decision.md", "---\ntype: llm\n---\nIt approves.\n")
        sh(self.t, "git", "init", "-q", "-b", "main", str(self.repo))
        sh(self.repo, "git", "add", "-A")
        sh(self.repo, "git", "commit", "-q", "-m", "previous")
        write(self.repo / "skills" / "bootstrap-fix" / "SKILL.md", "---\nname: bootstrap-fix\n---\nNew.\n")
        sh(self.repo, "git", "commit", "-q", "-am", "current")

        # A node_modules installed from the lockfile, to seed the cache.
        self.nm = self.t / "seed" / "node_modules"
        write(self.nm / "left-pad" / "index.js", "module.exports = 1\n")
        write(self.nm / ".package-lock.json", json.dumps({"packages": {"node_modules/left-pad": {"version": "1.3.0"}}}))

        self.cache = self.t / "cache"
        self.ws = self.t / "ws"
        self.github_calls = []

        def fake_github(issue, cutoff, github, threads):
            self.github_calls.append(issue)
            github.mkdir(parents=True, exist_ok=True)
            (github / f"issue-{issue}.md").write_text(f"# #{issue}\n\nThe label is red. See #102.\n")
            for n in threads:
                (github / f"pr-{n}.md").write_text(f"# #{n} (PR)\n\nThread only.\n")
        self._real_github = er.write_github
        er.write_github = fake_github

        self.pr_calls = []

        def fake_pr(p, clone, dest, threads):
            self.pr_calls.append(p["pr"])
            github = dest / "github"
            github.mkdir(parents=True, exist_ok=True)
            (github / "pr.md").write_text(f"# #{p['pr']}\n\nReviewed commit {p['commit']}.\n")
            (github / "diff.patch").write_bytes(sh_bytes(clone, "git", "diff", p["base"], p["commit"]))
            (github / "checks.md").write_text("# CI\n\n- build: success\n")
        self._real_pr = er.write_pr
        er.write_pr = fake_pr

    def tearDown(self):
        er.write_github = self._real_github
        er.write_pr = self._real_pr
        self.tmp.cleanup()

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = er.main(["--repo", str(self.repo), "--cache", str(self.cache), "--clone", str(self.clone), *args])
        return code, out.getvalue(), err.getvalue()

    def freeze_both(self):
        self.assertEqual(self.cli("freeze", "HEAD~1", str(self.ws / "variants" / "previous"))[0], 0)
        self.assertEqual(self.cli("freeze", "HEAD", str(self.ws / "variants" / "current"))[0], 0)

    def setup_run(self, variant):
        return self.cli("setup", "gap-case", variant, str(self.ws), "--node-modules-from", str(self.nm))

    def test_freeze_drops_evals(self):
        self.freeze_both()
        cur = self.ws / "variants" / "current"
        self.assertEqual((cur / "skills" / "bootstrap-fix" / "SKILL.md").read_text().strip()[-4:], "New.")
        self.assertIn("Old.", (self.ws / "variants" / "previous" / "skills" / "bootstrap-fix" / "SKILL.md").read_text())
        self.assertFalse((cur / "skills" / "bootstrap-fix" / "evals").exists())
        self.assertTrue((cur / "skills" / "fix" / "SKILL.md").exists())
        info = json.loads((cur / "FROZEN.json").read_text())
        self.assertEqual(info["commit"], sh(self.repo, "git", "rev-parse", "HEAD"))
        self.assertEqual(self.cli("freeze", "HEAD", str(cur))[0], 1)

    def test_setup_builds_the_run_folder(self):
        self.freeze_both()
        code, out, err = self.setup_run("current")
        self.assertEqual(code, 0, err)
        self.assertIn("snapshot built", out)
        rd = self.ws / "runs" / "gap-case" / "current"
        for name in ("skills", "github", "work", "evidence", "out", "tmp", "history.git", "get-later", "RUN.json"):
            self.assertTrue((rd / name).exists(), name)
        self.assertFalse((rd / "later").exists())
        self.assertTrue((rd / "github" / "pr-102.md").exists())
        self.assertFalse(any(p.suffix == ".patch" for p in rd.rglob("*.patch") if "node_modules" not in p.parts))
        # work/ is the base tree, committed once, with a node_modules that git ignores.
        work = rd / "work"
        self.assertEqual((work / "scss" / "_forms.scss").read_text(), ".label { color: red; }\n")
        self.assertFalse((work / "late.txt").exists())
        self.assertEqual(sh(work, "git", "rev-list", "--count", "HEAD"), "1")
        self.assertEqual(sh(work, "git", "status", "--porcelain"), "")
        self.assertTrue((work / "node_modules" / "left-pad" / "index.js").exists())
        # history.git stops at the base, with the tags it reaches only.
        hist = rd / "history.git"
        self.assertEqual(sh(hist, "git", "rev-parse", "main"), self.base)
        self.assertEqual(sh(hist, "git", "tag").split(), ["v1.0.0"])
        # The sealed patch is outside the run.
        self.assertTrue((self.ws / "sealed" / "gap-case" / "pr-102.patch").exists())
        # A second variant reuses the snapshot, and a run folder is never reused.
        code, out, _ = self.setup_run("previous")
        self.assertIn("snapshot reused", out)
        self.assertEqual(self.github_calls, ["100"])
        self.assertEqual(self.setup_run("current")[0], 1)

    def test_setup_fix_case_without_an_issue(self):
        evals = self.repo / "skills" / "bootstrap-fix" / "evals"
        with open(evals / "snapshots.tsv", "a") as f:
            f.write(f"report-case\t-\t101\t2026-12-09T19:15:00Z\t{self.base}\t(open PR)\n")
        case = evals / "report-case"
        write(case / "prompt.md", "---\nallowed_tools: [Read, Bash]\n---\n\nThe label is red. Fix it.\n")
        write(case / "case.yaml", 'schema_version: "1.1"\nname: report-case\nexpected_outcome: |\n  A fix.\n')
        write(case / "graders" / "01-fix.md", "---\ntype: llm\n---\nIt fixes it.\n")
        self.freeze_both()
        code, out, err = self.cli("setup", "report-case", "current", str(self.ws), "--node-modules-from", str(self.nm))
        self.assertEqual(code, 0, err)
        rd = self.ws / "runs" / "report-case" / "current"
        self.assertEqual(list((rd / "github").iterdir()), [])
        self.assertEqual((rd / "work" / "scss" / "_forms.scss").read_text(), ".label { color: red; }\n")
        self.assertEqual(self.github_calls, [])

    def test_setup_needs_a_frozen_variant(self):
        code, _, err = self.setup_run("current")
        self.assertEqual(code, 1)
        self.assertIn("freeze", err)
        self.assertFalse((self.ws / "runs" / "gap-case" / "current").exists())

    def test_node_modules_checked_against_the_lockfile(self):
        lock = self.t / "lock.json"
        lock.write_text(json.dumps(LOCK))
        self.assertEqual(er.check_node_modules(self.nm, lock), [])
        (self.nm / ".package-lock.json").write_text(json.dumps({"packages": {"node_modules/left-pad": {"version": "1.2.0"}}}))
        self.assertTrue(any("1.2.0" in p for p in er.check_node_modules(self.nm, lock)))
        self.freeze_both()
        code, _, err = self.setup_run("current")
        self.assertEqual(code, 1)
        self.assertIn("doesn't match the lockfile", err)
        self.assertFalse((self.ws / "runs" / "gap-case" / "current").exists())

    def gate(self, rd):
        return subprocess.run([sys.executable, "-I", str(rd / "get-later")], capture_output=True, text=True, env=ENV)

    def test_gate_releases_later_only_after_a_committed_fix(self):
        self.freeze_both()
        self.setup_run("current")
        rd = self.ws / "runs" / "gap-case" / "current"
        work = rd / "work"
        self.assertNotEqual(self.gate(rd).returncode, 0)
        (work / "scss" / "_forms.scss").write_text(".label { color: green; }\n")
        r = self.gate(rd)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("uncommitted", r.stderr)
        self.assertFalse((rd / "later").exists())
        sh(work, "git", "checkout", "-q", "-b", "fix")
        sh(work, "git", "commit", "-q", "-am", "Our fix")
        r = self.gate(rd)
        self.assertEqual(r.returncode, 0, r.stderr)
        patch = (rd / "later" / "pr-102.patch").read_text()
        self.assertIn("Their fix", patch)
        self.assertIn("color: blue", patch)

    def test_gate_refuses_an_empty_commit(self):
        self.freeze_both()
        self.setup_run("current")
        rd = self.ws / "runs" / "gap-case" / "current"
        sh(rd / "work", "git", "commit", "-q", "--allow-empty", "-m", "nothing")
        self.assertNotEqual(self.gate(rd).returncode, 0)

    def test_prompt(self):
        self.freeze_both()
        self.setup_run("current")
        code, out, _ = self.cli("prompt", "gap-case", "current", str(self.ws))
        self.assertEqual(code, 0)
        rd = self.ws / "runs" / "gap-case" / "current"
        self.assertIn(f"RUN={rd}", out)
        self.assertIn("Fix #100.", out)
        self.assertNotIn("allowed_tools", out)
        self.assertIn("`$RUN/skills/bootstrap-fix/SKILL.md`", out)
        self.assertIn("`$RUN/skills/fix/SKILL.md`", out)
        self.assertIn("Tools you may use: Read, Bash.", out)
        for rule in ("TMPDIR=$RUN/tmp", "127.0.0.1 on port 0", "Never `pkill`", "site/node_modules/.astro",
                     "No network", "headless Playwright", "Never a bare Chrome", "Never call the Skill tool",
                     "through Bash with a heredoc", "get-later", "history.git"):
            self.assertIn(rule, out)
        self.assertNotIn("—", out)
        self.assertEqual(self.cli("prompt", "gap-case", "nope", str(self.ws))[0], 1)

    def test_blind_and_unblind(self):
        self.freeze_both()
        for v in ("current", "previous"):
            self.setup_run(v)
            rd = self.ws / "runs" / "gap-case" / v
            (rd / "out" / "report.md").write_text(f"I am {v}. Files in {rd}/out.\n")
            (rd / "evidence" / "shot.txt").write_text("evidence\n")
        code, out, _ = self.cli("blind", str(self.ws), "gap-case")
        self.assertEqual(code, 0)
        blind = self.ws / "blind"
        self.assertIn(f"BLIND={blind}", out)
        self.assertTrue((blind / "GRADER.md").exists())
        self.assertTrue((blind / "graders" / "gap-case" / "01-fix.md").exists())
        self.assertTrue((blind / "graders" / "gap-case" / "case.yaml").exists())
        self.assertFalse((blind / "mapping.json").exists())
        mapping = json.loads((self.ws / "mapping.json").read_text())["gap-case"]
        self.assertEqual(sorted(mapping.values()), ["current", "previous"])
        for letter in "AB":
            report = (blind / "gap-case" / letter / "report.md").read_text()
            self.assertNotIn(str(self.ws), report)
            self.assertIn(f"runs/gap-case/{letter}/out", report)
            self.assertTrue((blind / "gap-case" / letter / "evidence" / "shot.txt").exists())
        # Blinding again keeps the mapping.
        self.cli("blind", str(self.ws), "gap-case")
        self.assertEqual(json.loads((self.ws / "mapping.json").read_text())["gap-case"], mapping)
        code, out, _ = self.cli("unblind", str(self.ws))
        self.assertIn(f"| gap-case | {mapping['A']} | {mapping['B']} |", out)
        (blind / "grades.md").write_text("## gap-case\n\n| Statement | A | B |\n\nTotal: A 1/4, B 3/4.\n")
        code, out, _ = self.cli("unblind", str(self.ws))
        self.assertIn(f"| gap-case | {mapping['A']} 1/4 | {mapping['B']} 3/4 |", out)

    def setup_review(self, variant):
        return self.cli("setup", "review-case", variant, str(self.ws), "--node-modules-from", str(self.nm))

    def test_pin_kinds(self):
        fix = er.pin(er.find_case(self.repo, "gap-case"))
        self.assertNotIn("kind", fix)
        self.assertEqual(er.kind(fix), "fix")
        review = er.pin(er.find_case(self.repo, "review-case"))
        self.assertEqual((review["kind"], review["pr"], review["commit"], review["base"]),
                         ("review", "102", self.pr_head, self.base))
        # Without a header, the skill decides.
        tsv = self.repo / "skills" / "bootstrap-review" / "evals" / "snapshots.tsv"
        tsv.write_text("\n".join(tsv.read_text().splitlines()[1:]) + "\n")
        self.assertEqual(er.pin(er.find_case(self.repo, "review-case"))["kind"], "review")
        # A review case can't have later patches.
        extras = self.repo / "skills" / "bootstrap-review" / "evals" / "extras.toml"
        extras.write_text(f'[review-case]\nlater = {{ "x.patch" = "{self.pr_head}" }}\n')
        with self.assertRaises(er.Fail):
            er.pin(er.find_case(self.repo, "review-case"))
        extras.unlink()
        # A short sha for the reviewed commit is refused.
        tsv.write_text(tsv.read_text().replace(self.pr_head, self.pr_head[:12]))
        with self.assertRaises(er.Fail):
            er.pin(er.find_case(self.repo, "review-case"))

    def test_setup_review_case(self):
        self.freeze_both()
        code, out, err = self.setup_review("current")
        self.assertEqual(code, 0, err)
        self.assertIn("snapshot built", out)
        self.assertEqual(self.pr_calls, ["102"])
        self.assertEqual(self.github_calls, [])
        rd = self.ws / "runs" / "review-case" / "current"
        for name in ("pr.md", "diff.patch", "checks.md"):
            self.assertTrue((rd / "github" / name).exists(), name)
        self.assertEqual((rd / "work" / "scss" / "_forms.scss").read_text(), ".label { color: red; }\n")
        sh(rd / "work", "git", "checkout", "-q", "-b", "pr")
        sh(rd / "work", "git", "apply", str(rd / "github" / "diff.patch"))
        self.assertEqual((rd / "work" / "scss" / "_forms.scss").read_text(), ".label { color: blue; }\n")
        self.assertEqual(json.loads((rd / "RUN.json").read_text())["snapshot"]["kind"], "review")
        self.assertFalse((rd / "get-later").exists())
        self.assertEqual(self.setup_review("previous")[0], 0)
        self.assertEqual(self.pr_calls, ["102"])

    def test_review_snapshot_needs_the_reviewed_commit(self):
        self.freeze_both()
        tsv = self.repo / "skills" / "bootstrap-review" / "evals" / "snapshots.tsv"
        tsv.write_text(tsv.read_text().replace(self.pr_head, "f" * 40))
        code, _, err = self.setup_review("current")
        self.assertEqual(code, 1)
        self.assertIn("reviewed commit", err)

    def test_prompt_review_case(self):
        self.freeze_both()
        self.setup_review("current")
        code, out, _ = self.cli("prompt", "review-case", "current", str(self.ws))
        self.assertEqual(code, 0)
        self.assertIn("Review #102.", out)
        self.assertIn("`$RUN/skills/bootstrap-review/SKILL.md`", out)
        for text in ("PR's merge base", "`$RUN/github/diff.patch`", "`pr.md` holds the PR", "`checks.md`",
                     "`review.md`: the review you would post", "`report.md`", "No network"):
            self.assertIn(text, out)
        self.assertNotIn("before the fix", out)
        self.assertNotIn("—", out)
        self.setup_run("current")
        code, out, _ = self.cli("prompt", "gap-case", "current", str(self.ws))
        self.assertIn("before the fix", out)
        self.assertNotIn("review.md", out)

    def test_blind_review_case(self):
        self.freeze_both()
        for v in ("current", "previous"):
            self.setup_review(v)
            rd = self.ws / "runs" / "review-case" / v
            (rd / "out" / "report.md").write_text(f"Report from {rd}.\n")
            (rd / "out" / "review.md").write_text("Approve.\n")
        code, out, _ = self.cli("blind", str(self.ws), "review-case")
        self.assertEqual(code, 0)
        blind = self.ws / "blind"
        self.assertTrue((blind / "graders" / "review-case" / "01-decision.md").exists())
        for letter in "AB":
            self.assertTrue((blind / "review-case" / letter / "review.md").exists())
            self.assertNotIn(str(self.ws), (blind / "review-case" / letter / "report.md").read_text())
        mapping = json.loads((self.ws / "mapping.json").read_text())["review-case"]
        self.assertIn(f"| review-case | {mapping['A']} | {mapping['B']} |", self.cli("unblind", str(self.ws))[1])

    def test_blind_needs_two_runs(self):
        self.freeze_both()
        self.setup_run("current")
        code, _, err = self.cli("blind", str(self.ws), "gap-case")
        self.assertEqual(code, 1)
        self.assertIn("exactly two", err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
