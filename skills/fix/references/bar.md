# The bar

Read it before you call a fix done. Every point gets checked for this change, or the report says why
it doesn't apply. A point that doesn't apply still gets its line.

## History

When it isn't certain whether the docs or the code are wrong, and always when the issue is about
something that was removed, renamed or changed behaviour:

- Find the change: `git log -S'<string>' -- <paths>` for when a string appeared or left,
  `git log --follow -- <file>` across renames and moves, `git blame` on the line.
- Read the commit and its PR (`gh pr view <n>`): the title, the body and, for a squashed PR, the list
  of commits in its message. Their intent decides the direction. Removed on purpose means the docs
  are the leftover. Removed by accident means the code regressed.
- Read what else the same commit removed or changed. The issue usually names one leftover of a
  change that left several.
- Compare the old behaviour with the new one, not only the names: states, defaults, events. A
  rename that lost a state is a behaviour change.
- Cite the commit or PR in the description, so a reviewer doesn't redo the search.
- **Document or remove?** When something exists but was never documented and the thread asks which
  (opinions, no maintainer's answer), the history decides. It's a leaked internal when all of these
  hold: it came in with a PR that wasn't about that API (a homepage, a docs page), it was never
  documented, it has one internal use, and it goes against the component's own sizing or API rule.
  Then recommend removal: keep the internal use looking the same with what already exists, and add a
  migration line when it shipped in a release. Keep "document it" as the second branch.

## Every use case

Go deep into the context, so that every use case the change reaches is covered: every state, size
and variant, every place the same pattern lives, every page that shows it, right to left, dark mode,
a narrow width, 200% zoom, nested in other components. Fix the topic globally, not the one place the
issue names.

When the project's docs promise a contract (logical properties throughout, every component
keyboard-operable), that contract sets the scope: everything in the component that breaks it is the same
bug, even when the issue names one place or calls the rest a design question.
When the issue or the thread calls a choice a design question, or the change sets, changes or
removes a default that is one (a width, a spacing, a centering), look it up before you decide: the
platform guidelines (Apple's, Material's) and how established design systems and libraries ship the
same thing, in their docs and, when the docs don't say, their source. Cite what you found in the description, and say what
points the other way.

## Customization

When the change touches anything a project customizes (a token, a variable, a map, a custom property,
a default), the default rendering is only one case. Measure the change on customized builds too, base
against fix, and say what each path gives:

- the variable or map overridden at build time, and code that reads the value;
- the custom property overridden at run time, alone and with its siblings: a value that used to be
  fixed and now derives from another one can break a site that overrode only the others;
- the scale or palette the value comes from, overridden;
- a site that opts out (one color mode only, no dark mode) and a section scoped to another setting.

A regression for a site that customizes is still a regression: fix it in the change, or give it its
migration line.

## Accessibility

- The change itself: keyboard, focus visibility and order, screen reader names, roles and states,
  contrast, forced colors, reduced motion, target size.
- **What a screen reader announces.** When the change alters a name, a description, a role or a
  group, the accessibility tree only shows what the browser exposes, not what a reader says. You can't
  run a screen reader yourself (it takes over the screen), so the maintainer runs it. Hand them a
  manual protocol in the analysis, then wait for each result before the next step:
  - **One step at a time**: the page (a link), the keys, then the exact announcement you expect, word
    for word, and what a different one would mean. Spell out modifier keys the first time ("VO is
    Control+Option").
  - **The reader's main browser first** (Safari for VoiceOver), then the others you can reach on the
    same machine (Firefox).
  - **When you weigh another markup** for the same example, even one you end up dropping, build a
    static test page with each variant side by side, on the built CSS, with a button before each so
    Tab lands on the control. The protocol compares them one variant per step, so the maintainer
    hears the difference before the choice is made.
  - **Known differences**: Firefox folds `aria-describedby` into the main announcement, so
    VoiceOver's "read help" (VO+Shift+H) answers "no help text"; Safari can read it after a pause.
    Don't write a step around a command a browser doesn't support.

  The PR's Testing section gets the result. Never write an announcement nobody heard.
- **The advice too.** When docs recommend a pattern, check that pattern: contrast of the colours it
  suggests, color as the only cue, focus styles. Report a problem the advice exposes even when it was
  already there.
- **A recommended value is a guide, with its source.** When docs or a description recommend a number
  (a line length, a target size, a contrast ratio), cite where it comes from (a WCAG success
  criterion and its level, a platform guideline) and say what makes it vary (the font, the language,
  the content). Present it as a recommendation, never as the one right value.

## Performance

Selector cost, repaints and layout thrash, bundle size, extra requests, work on every page load.
Say when the change has none.

## Consistency

The rest of the codebase does the same thing a certain way: naming, tokens, mixins, the wording and
tone of the docs, how other pages refer to the same feature. Match it.

## Non-regression

The tests that fail before the fix and pass after. Then what CI doesn't cover, checked by hand on the
base and on the fix: the built output, the rendered page, the states and pages around the change.
Build the base side in a second worktree or from `git show <base>:<path>`, never with `git stash`:
worktrees of one clone share one stash list, so a pop can take another session's work.

A change to markup alone (a class or attribute removed, an element swapped) is checked by measuring
the rendered boxes of every element it touches, on the base and on the fix, at two widths, or by
testing `element.matches()` against the page's rules. Never by searching the selectors:
`:not([class], …)`, `:where()` and attribute selectors match in ways a text search misses.

## Migration impact

Who is upgrading and what changes for them. A removal, a rename or a behaviour change gets its line in
the migration guide, with the behaviour difference, not only the new name. Check that the guide covers
everything the same change removed. A removed API with no exact replacement gets the nearest one, and
the guide says what differs.

## CSS, Sass and JavaScript practice

- CSS: logical properties, custom properties over hard-coded values, no needless specificity, cascade
  layers respected, no `!important` unless the project's utilities use it.
- Sass: the project's variables, maps, functions and mixins. When the change alters the compiled CSS,
  diff the compiled output, base against fix, and keep the diff for the description.
- JavaScript: events and public methods checked before and after, with real input. No new global,
  listener leak or layout read in a loop.

## XSS

Any JavaScript change that touches the DOM: no `innerHTML` or attribute set from user content without
the project's sanitizer, no `eval`, no HTML built from strings that options or data attributes feed.

## The right DOM

The element that carries the meaning (`<button>` for an action, `<a>` for a link, a list for a list,
a `<dialog>`, a `<label>`), its native behaviour before ARIA, and markup a reader can copy from the
docs without breaking it.
