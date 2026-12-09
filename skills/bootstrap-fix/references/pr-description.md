# The PR description

Write it for a reviewer who has never seen the issue. They read it once, then the diff. The fix
skill's `references/pr-description.md` says what goes in it (voice, order, links, decisions, Testing,
what it never holds). This file adds Bootstrap's form.

**Paragraphs, then a Testing section.** Bootstrap's `AGENTS.md` asks for bulleted PR descriptions, and
the repository has a PR template with headings and checkboxes. This skill follows neither, by the
maintainers' choice: the body is plain paragraphs, the way their own merged fixes read, and the only
heading is `## Testing` (with its `###` groups), whose checks are bullets or a table, not paragraphs. Where the caller's or the project's rules disagree on
anything else, those rules win.

**Keys are `<kbd>` elements.** In the description, its Testing section and the reply on the issue (sentences,
tables and lists alike), a key the reader presses is `<kbd>Delete</kbd>`, a typed character
`<kbd>9</kbd>`, a combination `<kbd>Shift</kbd>+<kbd>Tab</kbd>`, never a bare word or inline code.
Before you hand the text over, search it for key names (Backspace, Delete, Tab, Enter, Escape, the
arrows) and typed characters. Titles show HTML as text, so a title names the key in words. Code
blocks keep their code as it is.

## Form

- **Title**: what the change does, in the style of the repository's merged PRs ("Fix invalid division
  in the list-inline-item margin"). Inline code in backticks is fine: GitHub renders it.
- **First line**: `Fixes #<n>` when the PR fixes all of the issue, `Closes #<n>` for a request,
  `Refs #<n>` when it fixes part of it. Never link or name an issue in a private repository.
- **Opening**: the problem and the fix in a few sentences. Link the page where the problem shows on
  getbootstrap.com, with its anchor (`https://getbootstrap.com/docs/6.0/utilities/colors/#colors`),
  and the PR that caused it. A port opens with "This is the v6 port of #<n>" (or v5), names its
  author, and says what differs from the merged PR.
- **Before and after**, right after the opening, for a visual change: a two-column table
  (`| Before | After |`), one row per pair, then one sentence on what the pictures show.
- **Then only what matters**: how it works where the diff doesn't say, why this approach over the
  alternative, a known limit.
- **Compiled CSS**: when the change alters the compiled CSS, the `diff -u` of `dist/css/bootstrap.css`
  in a `diff` block. It's the one place for a `<details>` block when it's long:
  `<details><summary>Compiled CSS diff</summary>`.
- **`## Testing`**, last: what was checked by hand, with the measured values (the fix skill says what
  to leave out).
- The caller's attribution or disclosure line ends it, when it has one.

## Once the PR exists

Netlify builds a deploy preview for every PR. Open the pages the change touches there
(`https://deploy-preview-<n>--twbs-bootstrap.netlify.app/docs/<version>/…`), check the change, and add
the links to the description. Before the PR exists, don't mention the preview at all.

A change to the commit once the PR exists (a co-author trailer, a fix asked in review) stays one
commit: amend it, check the tree is the one you meant, and push with `--force-with-lease=<branch>:<old
sha>` to our own branch only, never to a contributor's. Push the same commit to every other place the
caller keeps the branch (in twbs/triage, `issue-<n>-<base>`), and update the hashes it records.

## The reply on the issue

When the analysis confirms the bug, explains it, or says no fix should be made, the reply on the
issue keeps the same evidence in public: a short message, then a closed block.

- **The message**: thank the reporter, say what was confirmed or decided in the first sentence, and
  point to the PR that fixes it (or say one is coming, or why there won't be one). As long as what
  the reporter needs, and no longer.
- **The notes**, in `<details>` with a summary such as `<b>Notes</b>: the reproduction, the cause,
  and how to check it again`: the reproduction (the page, the Sass or the steps, as code), the cause
  with the lines linked, the measured values or screenshots before and after, what the fix changes
  and its limits, the same pattern found elsewhere, and what wasn't checked.

Nothing private, no local paths, screenshots referenced by file name for whoever posts. When a PR
fixes the issue, its Testing section holds the evidence: the reply points to the PR and has no notes.
A reply that only asks the reporter for a reproduction, or answers a question from the docs, has none
either.

## What it never holds

- Sections like "What was done", "How to review", "Test plan" or "Checklist", or the repository's PR
  template. `## Testing` is the one heading.
- Instructions to the reviewer: no "Decide", no "Try it" checkout commands, no "read file X".
- Notes about what happens if another PR merges first.
- A restatement of the diff line by line.

## Length

No word count. The description is as long as what the reviewer needs (the problem, the fix, why it's
done this way, its limits, the checks that weren't obvious) and no longer. A fix that needs a long
explanation usually needs a clearer change.
