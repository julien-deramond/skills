# Writing and checking the fix

## History

Read it before you decide where the bug is (the fix skill's bar, "History", has the method). In
Bootstrap:

- **v6 removed and renamed a lot on purpose.** A docs sentence about a class that no longer exists is
  usually a leftover of the PR that removed it. Find that PR with `git log -S'<class>' -- scss site`
  and read its commit list: mdo's cleanup PRs often name the removal in one line ("Remove colored links
  for theme utilities", #41968) and half-update the docs in another ("Fix broken link").
- **The docs moved from Hugo to Astro** (#41251): `site/content/docs/` became
  `site/src/content/docs/`. Use `git log --follow` on a docs page, or the history stops there.
- **The branches were renamed on 2026-10-08.** Commits and threads before that use `main` for v5 and
  `v6-dev` for v6.
- **Classes generated from a map.** A helper or utility loops over a Sass map (`$theme-colors`), so
  `git log -S'.link-light'` finds nothing. Read the map at the removing commit's parent
  (`git show <sha>^:scss/_theme.scss`) to know which classes it really removed then, and which had
  already gone with an earlier change.
- **Compare v5's behaviour with v6's.** Read the v5 source of a removed class on `v5-dev` (or in the
  removing commit's diff): which states it styled (`:hover` and `:focus`, say), not only its name.

## The change

- **Smallest, in the right place.** Change the rule, mixin, map or function that already handles
  the case. A new block next to it is a second place to keep in sync. A one-line fix stays one line.
- **The project's idiom.** Variables and tokens instead of hard-coded values, the project's mixins
  instead of raw properties, logical properties on v6, the existing naming. Match the code around it.
- **Fix the topic globally, never one component at a time.** The issue names one place, but the
  cause is a pattern. Find every place the same pattern lives (sibling components, every size and
  variant, the docs examples, RTL copies, the other bundler guides) and fix them all in the same
  branch, the same way, so everything works together. A fix that leaves the same bug next door is
  incomplete. The release line is the one exception: the other line gets its own backport branch.
- **A test when the change is testable.** A JavaScript change gets a unit test that fails before it
  and passes after (`js/tests/unit/`). A visual case that a unit test can't hold can get a page in
  `js/tests/visual/`. Sass has no rendering tests: the evidence is the compiled CSS diff.
- **Docs when behaviour or API changes.** An option, a default, a class or markup that changes
  updates its docs page. On v6, a breaking change gets its line in the migration guide.
- **A v5 API that v6 removed reaches the migration guide.** When the cause is a class, variable or
  option v6 removed, check `site/src/content/docs/guides/migration.mdx` maps it to its replacement,
  with the behaviour difference, and covers everything else the same commit removed. Keep
  `skills/bootstrap-v5-v6-migration/` in the repository in step with the guide.
- **A removal of something v5 never had goes in the next alpha's section.** It breaks only users of
  a v6 prerelease, so it doesn't belong in the v5-to-v6 changelog. Add it under the section for the
  next prerelease (`## Alpha 3 changes` after alpha 2 shipped, "when you upgrade from alpha 2"), in
  the form of the sections before it, creating the section when it doesn't exist yet. Check the tags
  (`git tag --contains <commit>`) to know which releases shipped it.
- **One topic, all of it.** Everything the topic reaches belongs in the branch. A different problem
  met on the way is a separate branch or a note in the report, never part of this fix.
- **The other Bootstrap sites follow getbootstrap.com.** icons.getbootstrap.com and
  blog.getbootstrap.com share their header and footer with the docs through `@twbs/bui`. Where a
  link differs between them, getbootstrap.com is the reference: the fix goes in BUI or the sister
  site, not in twbs/bootstrap. BUI holds the main site's links as defaults, so a sister site passes
  only its own section's link.
- **Backports are separate branches.** A v5 fix that v6 also needs, or the other way round, is a
  second branch on the other base, with the same direction name.
- **A port of a merged fix keeps its wording.** When the fix already merged on the other line
  (#42249 on `v5-dev`, ported to `main` for #41873), the merged text wins over the base's own style
  rules (`AGENTS.md` asks for ASD-STE100 on `main`, say): a maintainer already approved it, and two
  lines that word the same advice differently drift apart. Adapt only what the line needs: v6's page
  paths (`/components/alert`, not v5's `/components/alerts`), class names, components. Say in the
  analysis that you kept the wording over the style rule, and why.

## Checks

Never run `git stash`: every worktree of a clone shares one stash list, so a pop can take another
session's work. Build the base side in a second worktree, or read a base file with `git show
origin/<base>:<path>`, and set your own work aside as a commit on a throwaway branch.

Run the ones the change touches, from the base's `package.json`:

- Sass: `npm run css-lint`, then `npm run css` on both sides, and `diff -u` of
  `dist/css/bootstrap.css` between the base build and yours. Keep that diff for the description.
  Don't stop at `css-compile`: on `main` it leaves the custom properties without the `--bs-` prefix,
  which `css-prefix-main` adds, so its output is neither what ships nor what a page or a docs script
  reads (the range fill, say). `npm run css-test` when the change touches what it covers.
- A probe page on v6: `dist/js/*.js` are ES modules. Load them with `<script type="module">` from a
  local server on `127.0.0.1`, never `file://`: a plain `<script>` or a `file://` page loads no
  Bootstrap and shows nothing but a console error. Check the component initialised before you
  measure. `js-compile` doesn't rebuild the `.min` files; `npm run js` does.
- JavaScript: `npm run js-lint`, and `npm run js-test-unit` on v6 or `npm run js-test-karma` on v5.
- Docs, and all a docs-only fix needs: every docs change runs `npm run docs-build`, then `docs-html-validate`, `docs-mdx`, `docs-md`
  and `docs-prettier-check` (or `docs-lint` where it exists). For each link the change adds or edits,
  open the built page and check the target page exists and the anchor's `id` is in its HTML.
- Docs that show a CSS or JS change: `docs-build` copies the tracked `dist/` into the site and
  serves the `.min` files, so it shows the base's Bootstrap until you build `dist/` first (`npm run
  dist`). On `v5-dev` the production pages also carry SRI hashes from `config.yml` on those files, so
  a locally built `dist/` is blocked: compare in a dev server (`npm run docs-serve`), or strip
  `integrity` in your probe and say so. Serve the built `_site` from its root (`npm run
  docs-serve-only`), since its links are absolute.
- Markup only (a class or attribute dropped from the docs or examples): measure the boxes of the
  components it touches on each changed page, the base build against yours, at two widths. Never
  conclude from a search of the selectors. The docs' `.prose` container (`scss/content/_prose.scss`)
  styles class-less headings, paragraphs, links and lists, so dropping a class restyles an element
  inside an example whose wrapper lacks `.not-prose`.
- Size: the `bundlewatch` budget in `.bundlewatch.config.json`. Raise it in the same commit when the
  fix needs it, in steps of 0.25 kB.

Build and run everything with the Node version in `.nvmrc` (`nvm use` or `fnm use`). Another version
gives other sizes, and a budget raised from them is wrong. When that version isn't installed, say so in
the report.

Then revert `dist/` and `js/dist/`.

## The impact on everything the fix touches

Check every component the change modifies, not only the case in the issue: all its states (hover,
focus, active, disabled, read-only, validation, checked), sizes and variants, every usage in the
docs and examples, and the odd ones (nested in other components, inside a dialog, a drawer or an
input group, long or wrapping content, right to left, dark mode, a narrow width, 200% zoom). A
regression in a case nobody reported is still a regression. The report lists what was checked and
what wasn't.

A change to a token, a Sass map or a `--bs-*` custom property also checks the customized builds
(the bar's "Customization"), compiled and rendered on both sides: `$theme-colors` overridden
(`defaults()` merges only the top level, so overriding a color replaces its whole map), user Sass that reads
`map.get($theme-colors, …)`, each `--bs-*` sibling overridden on `:root` without the one that changes
(for a theme color: `--bs-<color>-bg` and `-contrast` without `-base`), the palette scale
(`--bs-gray-*`) overridden, a light-only site (`color-scheme: light`), and a nested `data-bs-theme`
section. Measure what readers get (the contrast of `contrast` on `base`, say), not only the CSS.
A run-time override of a component token goes on the element that declares it: `tokens()` sets
`--bs-avatar-*` on `.avatar` itself, so the same property set on a parent wrapper changes nothing.

A JavaScript change also checks the component's events and public methods, on the base and on the
fix, with real input: which events fire, how many times and with what values, for every key, click
and method call the change reaches. That includes the ones that change nothing, such as
<kbd>Delete</kbd> after the last character or <kbd>Backspace</kbd> in an empty field: a plain input
fires nothing there. Count the events in the probe and in a unit test, not only the value and the
DOM.

When the change replaces one DOM API with another, state what differs between them and test it:

- **Targets from another frame.** `target instanceof Element` is false for an element of an iframe,
  since each frame has its own `Element`. A handler that guards with it misses the match there.
  Check `nodeType` or the element's own methods instead, and probe with an iframe.
- **Selector semantics.** `element.closest(':scope > .x')` and `element.querySelectorAll(':scope >
  .x')` don't resolve `:scope` the same way: `closest()` tests the element and its ancestors, with
  `:scope` as the element itself, while `querySelectorAll()` looks down from it. Say which one the old
  code relied on, and probe a selector that uses `:scope`.
- **A test that can't fail.** `expect(() => el.dispatchEvent(event)).not.toThrow()` and the same around
  `el.click()` never fail: an error in a listener doesn't reach the caller, it fires `error` on
  `window`. Listen for that event, or spy on the handler, and check the test fails on the base.

## Right to left and forced colors

- **No RTL build on v6.** v6 dropped RTLCSS: its RTL page promises logical properties throughout, so
  a physical `left`, `right`, `margin-left` or `padding-right` in v6 component CSS is a bug, unless it's
  symmetric (`left` and `right` set to the same value) or set per placement (the popover and tooltip
  arrows). That contract sets the scope: fix every physical property of the component, not only the
  one the issue names (the avatar stack's margins and its status dot's `right` go together), and
  search `scss/` for the same leftover in other components before you call it done.
- **Scrollbar gutter.** With `scrollbar-gutter: stable` on the root, the reserved strip sits on the
  inline-end side in left-to-right and on the inline-start side (the left edge) in right to left.
  Measure the gap on the side where it really is in each direction, not the one the task or the issue
  names, and probe a short page and a scrolling one.
- **Forced colors.** Emulate `forcedColors: 'active'` and look at the result. System color keywords
  (`Canvas`, `CanvasText`, `ButtonText`, `Highlight`, `GrayText`) survive forcing, even through
  `var()`. `currentcolor` doesn't survive forcing, so measure what it resolves to. Text on a
  colored background needs `forced-color-adjust: none` on that element, with system colors set
  by hand (a backplate). `forced-color-adjust` is inherited, so a child such as a range thumb takes
  it from its parent. Transparent borders turn visible, so check the box sizes. Set the forced-colors
  properties on the element that consumes them, not through a token on a parent, or an author's
  override of the token wins. Playwright's Firefox ignores `forcedColors` emulation: say so rather
  than claiming a Firefox check.

## Evidence for a visual change

A change is visual when it can change how something looks. Take the same page, width, theme and
state on both sides, base and fix, so the two line up: screenshots in pairs, or a computed-value
table when the change is a few pixels. Check the states the change can reach (hover, focus, disabled,
validation, dark mode, right to left, a narrow width) and the pages around it, since a global rule
shows its regressions elsewhere.

**A class people use in their own layouts** (a width, an alignment, a display, a default spacing on
a content wrapper or a component) reaches pages we don't host, and the docs are one use among many.
Build one test page with the layouts it goes into: a full-width `.container-fluid`, a `.container`
past the breakpoint where it's wider than the change's threshold, a grid column, a card body, a direct
child of a flex or grid container (a `.card` without `.card-body`, a `.d-flex.flex-column` page, a CSS
grid cell), and a narrow parent where nothing should change. Render it on the base and on each
direction at two widths, give a table of the measured width and offsets, and put the pairs that show
the bug and the pair that shows the cost in the description. Then measure every docs page that uses
the class, both sides: the docs can have the bug too.

**The docs serve the tracked `dist/`**, not the branch's Sass ("Checks"). A docs comparison built
without `npm run dist` on each side compares the base with itself. Before you trust one, read the
matched rules of one changed element (DevTools Protocol `CSS.getMatchedStylesForNode`) and check the
fix's CSS is the one applied.

Drive the browser with Playwright (`chromium.launch()`). When you have to run its Chromium binary
yourself, pass `--headless=new --use-mock-keychain --password-store=basic` and a throwaway
`--user-data-dir`. Without them, macOS asks the person at the machine for keychain access. For a
hover state, move the pointer and take a new screenshot after the move, never one from before it.

Clip a docs screenshot to the section that changed, and look at every image before you hand it over:

- `page.screenshot({ fullPage: true, clip })` takes page coordinates, but `locator.boundingBox()`
  returns viewport ones. Add `scrollX` and `scrollY` (or read `getBoundingClientRect()` plus the
  scroll in `page.evaluate`), or the clip lands on the top of the page. Two files of the same size
  for a before and after that should differ are the sign.
- The docs' navbar is sticky and covers the section in a full-page shot. Set `position: static` on
  the page's sticky and fixed elements first, leaving the component under test alone (a
  `.toast-container`, say).

## Branch and commit

- Name the branch the way the caller says. Without a rule, `issue-<n>-<base>`, then `-2`, `-3` for
  more directions on the same base.
- One commit, two at most, so it cherry-picks cleanly. The message is direct prose on what changes
  and why, in the style of the repository's recent commits.
