# The PR description

Read it before you write the description. It's for two readers: a maintainer who has never seen the
issue, and an agent that picks the PR up later. Both read it once, then the diff. The project skill
gives the form (title style, where the compiled diff goes). This file gives what goes in it. When the
project's own rules ask for another form (a PR template, a bulleted body), the project skill says which
wins. Without a project skill, follow the project's rules for the form and this file for the content.

## Voice

The author explaining their change to a colleague: short sentences, contractions, no marketing words,
no "This PR aims to". Say "I" for what the author did, checked or chose ("I rewrote the sentence", "I
couldn't check"). Say "we" only for the project's team or community ("we removed these classes in
v6"). Load the project's or the caller's writing rules when it has them.

## Order

1. **The closing keyword first**, on its own line: `Fixes #<n>` or `Closes #<n>` when the PR fixes all
   of the issue, `Refs #<n>` when it fixes part of it. A reader finds it without scrolling.
2. **A synthesis.** The problem and what the PR does about it, in a few sentences. A reader who stops
   there knows what they're approving.
3. **Before and after** for a visual change, right after the synthesis.
4. **The important parts**, the decisions and the history, as below.
5. **Testing**, last (below).

## Links

Link every place a reviewer would want to open: the live page or the section where the problem shows
(`https://getbootstrap.com/docs/6.0/utilities/colors/#colors`, not "the Colors page"), the commit or PR
that caused it, a permalink to the lines when it's in the code. A reviewer should reach the problem in
one click.

## What it holds

- **The important parts only.** How it works where the diff doesn't say, and nothing the diff already
  says. Never walk through the code line by line.
- **The decisions, with their pros and cons.** Each real choice (this approach over that one, this
  scope over a wider or narrower one), what it buys and what it costs. Name the alternatives you
  dropped and why. Write each pro and con as what it does for the people who use the result: the
  authors who write the markup and the readers of the page (content that no longer fits its layout,
  a table squeezed into a narrow column), never as a count of changed lines or pages. On a prerelease
  line (an alpha or a beta), weigh the final release's use: what an upgrade from an earlier
  prerelease changes is no argument for or against a direction.
- **The history when it decided something.** The commit or PR that caused the problem, in one
  sentence, linked, when it settles whether the docs or the code were wrong.
- **The compiled diff** when the source compiles to something users ship (the CSS from Sass, say):
  the `diff -u` of the output, base against fix.
- **Before and after screenshots** when the change is visual and a picture saves the reviewer a
  build: a Markdown table, `| Before | After |`, one row per pair, the changed part highlighted
  (an outline or an arrow) when it's small on the page. None for a text-only change.
- **The other PRs**: say who you credit and for what, by name and PR (`@lazerg's #43517`), or how ours
  differs. Never "it's credited in the commit" without the name.

## Testing

A `## Testing` section, with `###` headings when the checks fall into groups. It holds only what you
checked by hand on top of CI, with the measured values.

Write it so a person can scan it: one check per bullet (what you did, then what you saw), or a table
when several things got the same check (each link and where it goes, each size and its measure).
Never one paragraph that strings checks, URLs and values together. Shorten a long value to the part
that matters when the rest is obvious.

For a change with no intended visual change (docs, markup), the evidence is the measured "same size
on base and fix": a small table of the pages, the elements measured and the result. Each difference
it finds gets its cause in a bullet below the table.

A screen reader check the maintainer ran gets its own `###` heading: the reader, the browser and the
OS, what was done (Tab to the checkbox), and the exact announcement in quotes. Add the reader's caption
screenshot as `<img width="450" alt="…">`, never at full width. When variants were compared, a table
gives each markup and its announcement, with the part that differs in bold.

Leave out:

- What CI runs (lint, unit tests, the build).
- What any author obviously does: that a link you added opens the right place, that the page builds.
- The browser, unless the change carries a real cross-browser risk (a new CSS feature, a rendering
  quirk). Then name the browsers you checked, and the ones you couldn't.
- Checks that don't apply and absences ("no Sass changed, so no compiled diff"). Say nothing.
- What you couldn't check when it carries no risk for this change.
- The deploy preview. It's checked once the PR exists, and the description is updated then with links
  to its pages.

## What it never holds

- `<details>` blocks, except for long mechanical content a reviewer skims: a compiled CSS diff, a long
  log, a big table of measures.
- Notes about merge order or what happens if another PR merges first. The maintainers decide what
  gets merged.
- Instructions to the reviewer ("Decide", "Try it", "read file X").

## For agents

Keep facts checkable: name files, classes, commits and PR numbers in inline code or as `#<n>`, give
measured values with their unit, and say plainly what wasn't checked when it matters. No hedging
around a result you measured.
