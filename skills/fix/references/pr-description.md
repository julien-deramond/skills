# The PR description

Read it before you write the description. It's for two readers: a maintainer who has never seen the
issue, and an agent that picks the PR up later. Both read it once, then the diff. The project skill
gives the form (title style, sections, where the notes go). This file gives what goes in it.

## Voice

A person explaining their change to a colleague: first person plural, short sentences, contractions,
no marketing words, no "This PR aims to". Load the project's or the caller's writing rules when it
has them.

## What it holds

- **A synthesis first.** The problem and what the PR does about it, in a few sentences. A reader who
  stops there knows what they're approving.
- **The important parts only.** How it works where the diff doesn't say, and nothing the diff already
  says. Never walk through the code line by line.
- **The decisions, with their pros and cons.** Each real choice (this approach over that one, this
  scope over a wider or narrower one), what it buys and what it costs. Name the alternatives you
  dropped and why.
- **The history when it decided something.** The commit or PR that caused the problem, in one
  sentence, when it settles whether the docs or the code were wrong.
- **The compiled diff** when the source compiles to something users ship (the CSS from Sass, say):
  the `diff -u` of the output, base against fix.
- **Before and after screenshots** when the change is visual and a picture saves the reviewer a
  build: a Markdown table, `| Before | After |`, one row per pair, the changed part highlighted
  (an outline or an arrow) when it's small on the page. None for a text-only change.
- **Only the checks done by hand.** Never list what CI already runs (lint, unit tests, the build).
  List what you checked on top: the rendered page, a state, a browser, a measured value, a contrast
  ratio, and what you couldn't check.
- **The other PRs**: credit, comparison, or why ours supersedes, in one or two sentences.

## For agents

Keep facts checkable: name files, classes, commits and PR numbers in inline code or as `#<n>`, give
measured values with their unit, and say plainly what wasn't checked. No hedging around a result you
measured.
