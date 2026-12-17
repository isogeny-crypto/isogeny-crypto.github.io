# Maintaining

Everything not covered by [README.md](README.md) (build), [CONTRIBUTING.md](CONTRIBUTING.md) (how to contribute) or [STYLE.md](STYLE.md) (what a page contains). The wiki's principles are in both: the content's in [CONTRIBUTING.md](CONTRIBUTING.md#principles), the system's in [README.md](README.md#principles).

## Maintainers

| GitHub | Role | Contact (Code of Conduct reports) |
|---|---|---|
| [@gkorpal](https://github.com/gkorpal) | Lead | gkorpal@zohomail.in |

To add a maintainer: grant write access, and add a row here. `CITATION.cff` names no individuals (*Citation metadata*).

While there is one maintainer, they may push to `main` directly. From the second maintainer on, every change, maintainers' own included, goes through a pull request from its author's fork, approved by another maintainer (agreed 2026-12-16). *Why:* with several maintainers, direct pushes would go live unreviewed and could clash, and one route for everyone is simpler to document.

## Roadmap

`make lint` ends with the current status: schemes listed and pages, for each list. All *Progress* sections are `TODO`.

- **Until launch:** no new content, except the home-page text agreed in step 10b. The new build has been live since step 9; the remaining steps finish the guides.
- **Launch, 17 December 2026 (NZ time):** open to the public for every kind of contribution: new pages, new schemes, *Progress* entries and corrections. From then on, every contributor's change goes through a PR. If the new build isn't working and checked by then, the launch waits; it can be tried again later.

  *Why:* the lead maintainer has no time to write the remaining pages, so the wiki grows only if others can add content.

### Launch checklist

- [x] Every published page passes lint and the checks.
- [x] Every diagram has `fig-alt`.
- [x] Lint shows 0 warnings.
- [ ] Branch protection on `main` enabled ([settings](#repository-settings)).
- [x] Labels created: `error`, `new scheme`, `good first issue` (`claimed` deleted in step 10b).
- [ ] `good first issue`s opened for well-known *Progress* sections (SIDH, CSIDH).
- [ ] `CITATION.cff` authorship policy decided.
- [ ] Announced (Isogeny Club, Leuven Isogeny Days, …).

## Launch plan

Temporary: the route from today's site to opening the wiki to public contributions. The last step moves its lasting parts into the permanent sections and deletes this one.

**Goal.** Researchers who know isogenies but not GitHub or web tooling can contribute content. The system underneath is stable in the way Debian is: few dependencies, Debian-stable tools, pinned versions, and one planned upgrade a year. After launch, the focus is content; the system changes rarely and deliberately. The principles this plan serves are in README.md and CONTRIBUTING.md (step 9).

**Precedence.** Until a step updates them, other parts of this repository describe the old setup: the rest of this file, README.md, CONTRIBUTING.md and `.github/` still mention Quarto, npm, the zip preview and the `gh-pages` branch. Where they disagree with this plan, the plan wins.

### Progress

- [x] 0. Maintainer machine on Debian 13
- [x] 1. Build system in `site/`
- [x] 2. Diagrams with TeX
- [x] 3. Maths as MathML
- [x] 4. Page layout features
- [x] 5. Content rules and tools
- [x] 6. Checks
- [x] 7. CI and deployment
- [x] 8. Portability and maintainability
- [x] 9. Switch over
- [x] 10a. Threat model and code audit
- [x] 10b. Browser trial
- [x] 11a. Local route, written in a fresh local trial
- [x] 11b. Documentation
- [ ] 12. A container for local work
- [ ] 13. Launch

### How each step is worked

- **One step per work session, in order.**
  - Work happens on `main`, the only branch in the org's repository (changed in step 10). Steps 1–9 were worked on `pandoc-build`, which `main` now contains; it is deleted, and the prototype is kept as the tag `prototype-pandoc`.
  - Every push to `main` runs `make test` in CI and, if it passes, publishes the site; check locally with `make test` first. A change that takes several commits stays on the maintainer's computer, or goes to their fork for a preview, until it is whole.
- **Agents plan, get approval, then work in the repository.**
  - The plan lives in this file, in Git. Agents keep it up to date here, not in an assistant's plan mode or memory.
  - Before any work, the session proposes its plan, worked out from what it knows. It runs no trials or experiments to prepare the plan. The plan says what will be done and why, which files will be created, changed, moved or deleted, which commands will be run, and which decisions the maintainer needs to make.
  - Each decision lists its options, each with pros and cons, then a recommendation.
  - Once the maintainer approves, the session carries out the plan in the repository itself, on the step's branch. Builds go to `docs/`, never to a scratch folder elsewhere.
  - If something does not work out and a decision is needed, the session stops, asks, and continues once answered. Anything outside the approved plan needs approval again.
  - It makes no choice of its own and assumes nothing. Approved decisions are recorded in this file.
- **Agents have read-only access to Git and GitHub.**
  - They may only read, with commands such as `git status`, `diff`, `log`, `show`, `ls-files` and `blame`, and `gh` commands that view or list.
  - Everything that changes the repository's history, index, branches or remotes, or anything on GitHub, is for humans only. That covers `git add`, `rm`, `mv`, `restore --staged`, `reset`, `commit`, `switch`, `checkout`, `rebase`, `merge`, `stash`, `fetch`, `pull` and `push`, and `gh` commands that create, edit, comment on, merge or close anything.
  - Agents move or delete files with ordinary file operations and leave staging to the maintainer.
- **The repository is self-contained.** Agents keep no work outside the repository: no scratch builds or files, and no assistant memory notes. Tests worth running belong in the repository's checks.
- **Agents stay inside the maintainer's Debian (WSL).** They start no Windows program (browsers included) and touch no Windows file; a check that needs Windows, such as a browser trial, is the maintainer's, from instructions the session writes (agreed 2026-12-16, in step 10a).
- **A step ends when its "Done when" checks pass.** The session reports what changed and stops. The maintainer reviews, commits, pushes and ticks the step.
- **When something turns out differently from this plan:**
  - Use the step's fallback if it keeps the decisions below intact, and say so in the report.
  - If a decision would have to change, stop and ask.
  - The *Why* given with each decision and step is the test of whether a change keeps its intent.
- **No new content until launch.** Existing pages change only where a step requires it. Pages are renamed `.qmd` → `.md` in step 9.
- **Human authorship only.** Commits and PRs carry no AI co-author or "generated with" lines.
- **Everything a later session needs is in this repository.** Nothing is kept anywhere else, so record any new decision here.
- **New dependencies:**
  - Justify each one against the goal, preferring Debian packages, Python's standard library, or a little code of our own.
  - Back proposals with a test or a prototype. The website rendered by `make preview` can serve as the test.
  - Credit any code taken from elsewhere, and say plainly when code is written from scratch.
- **Scheme content belongs to the maintainers.** Scheme names, discs, `broken` years and bibliography policy are theirs to decide: flag suspected errors, don't fix them. Changes to policy or tooling beyond this plan need agreement first.

### Findings behind the plan

These are from the audit and tests of 2026-12-14.

**The starting point.**
- The site was built by Quarto on GitHub's `ubuntu-latest` runner. The version was pinned to 1.9.38 in CI, but the maintainer had 1.10.6 locally, and the latest release was 1.11.9.
- Diagrams were drawn by node-tikzjax, under Node and npm.
- Readers' browsers loaded maths with MathJax from a CDN.
- A third-party action pushed the built site to the `gh-pages` branch.

**What we found:**

- **Versions drifted without anyone choosing.**
  - `ubuntu-latest` moved to Ubuntu 26.04 unannounced.
  - The Quarto versions in CI and locally differed.
  - Node 20 and Python 3.10 had reached end of life.
- **node-tikzjax was the weakest link.**
  - It has one maintainer and no releases. Its TikZJax engine has been untouched since 2024.
  - It brings 134 npm packages and was the only reason for Node.
  - It lacks packages (`tikz-cd`) and fonts (`\mathfrak` was unreliable).
  - Real TeX from Debian 13 rendered all 14 diagrams correctly: about 0.4 s each, 300 KB in total against 2.0 MB.
- **Quarto is dependable but heavy, and only lightly used here.**
  - In its favor: MIT license, maintained by Posit, 175 contributors.
  - Against it: 442 MB installed, not in Debian, several releases a year with many patch releases, and about 2,000 open issues and PRs.
  - The site uses a small part of it. An upgrade from 1.9 to 1.10 changed only the theme CSS.
  - Our filters used just two Quarto-specific calls, and plain Pandoc renders our pages.
- **Pandoc is the real core either way.** Citations, maths and the Lua filters all come from it. It has been maintained since 2006 and packaged in Debian for over 15 years.
- **No mature lighter Pandoc-based website tool was found,** only small single-maintainer projects. The website layer is therefore either Quarto or our own thin code.
- **The prototype of our own,** about 430 lines on Debian 13 (branch `prototype-pandoc`):
  - built all 27 pages in 4 s, or 8 s including diagrams;
  - produced a 1.4 MB site, against 3.6 MB;
  - converted all maths to MathML with no failures;
  - looked comparable to the Quarto site.

  The maintainer chose it over Quarto for long-term stability. Tests and review must earn its trust.
- **Every reader depended on two outside CDNs:** MathJax, unpinned at `@3`, and a polyfill.
- **Deployment ran a third-party action with write access** to the repository.
- **Debian 13 packages every tool we need:** Pandoc 3.1.11, Python 3.13, a TeX Live 2024/25 snapshot, dvisvgm 3.4.4, make 4.4 and Git 2.47. The one missing piece is `standalone.cls`, which is in the large `texlive-latex-extra`.
- **The contribution docs assumed command-line skills.** Their jargon, and the sentences about "the template" and the "site-preview artifact", lost even the maintainer. Someone who avoids a local setup will not download and unzip a preview either.

### Decisions

Agreed on 2026-12-14. Change one only by agreement, and record the change here.

**Toolchain**

- **Build:** Pandoc plus our own thin layer in `site/`: HTML template, CSS, JavaScript, Lua filters, Python tools, fonts, CSL, page templates. Quarto, Node/npm, node-tikzjax, Bootstrap and every CDN are removed.
  - *Why:* the fewest dependencies, none of them fast-changing. Every line is ours and small.
- **Reference platform: Debian stable.**
  - CI runs in a `debian:13` container pinned by digest, using Debian packages only: `pandoc python3 make git texlive-latex-base texlive-latex-recommended texlive-pictures texlive-fonts-recommended dvisvgm` (`tidy` dropped in step 5).
  - Contributors on other systems need Pandoc 3.1.3+, Python 3.12+, TeX Live 2024+ with dvisvgm (not MiKTeX or other TeX distributions; changed in step 2), GNU make 3.81+ and Git 2.43+. (Changed in step 11b, the maintainer, 2026-12-17: each minimum is the oldest version tested. Pandoc, Python, TeX Live and Git are Ubuntu 24.04's, which passed `make test`; make is macOS's. Before: Pandoc 3.1.11, TeX Live 2022, make and Git unversioned. Then TeX Live 2024, for LuaTeX's known flaws: *Trial log (step 11b, other systems)*.)
  - Maintainers and CI test only Debian (changed in step 7: the Windows and macOS CI job is dropped). The other systems are documented routes; breakage there is found when a contributor reports it. (Changed in step 11b: Ubuntu, Fedora, openSUSE, Arch and macOS were each tried once, 2026-12-17, and README.md gives the commands that passed; they are tried again in each yearly window.)
  - *Why:* Debian holds versions fixed for about two years and ships only security fixes. The same packages run locally and in CI, so nothing drifts. Stating requirements, rather than an operating system, keeps the build open to Windows, macOS and other distributions. A CI job for those would have needed install scripts for TeX on each, the most fragile part of CI, to test routes maintainers don't support.
- **Local setup in the guides:** the requirements list is the contract. Each system gets its own package-manager route, and **only Debian is guaranteed**.
  - **Debian** (guaranteed) and Ubuntu: `apt`.
  - **Windows:** WSL with Debian (`wsl --install -d Debian`, then the `apt` line) is the guaranteed route. Native Windows isn't supported: the diagram sandbox needs a Unix system, so the build refuses to run there. (Changed 2026-12-17, in step 11b; before, a `winget` route was shown as untested.)
  - **macOS:** Homebrew, with BasicTeX or Homebrew's `texlive` (tried in step 11b, 2026-12-17, on GitHub's macOS machines).
  - **Other Linux:** `dnf` (Fedora), `zypper` (openSUSE), `pacman` (Arch) (tried in step 11b, 2026-12-17).
  - **ChromeOS** (added 2026-12-15): the Linux development environment (Crostini) is a Debian container, so the Debian route applies unchanged once it runs Debian 13. Check with `cat /etc/debian_version`; if it is older, upgrade as in step 0's fallback. Not tested on a Chromebook, and managed school or work Chromebooks may have Linux switched off.
  - Every untested route also links each tool's official download page, so readers can work out the equivalent for anything not covered.
  - Package names differ between managers. The session writing them checks each against the manager's own search (`winget search`, formulae.brew.sh, packages.fedoraproject.org, software.opensuse.org, archlinux.org/packages) and records the date checked.
  - *Why:* people should be able to work on their own system with minimal effort, while support stays limited to the one route maintainers test.
- **Commands:** a Makefile (`make build`, `preview`, `lint`, `check`, `test`, `clean`, plus the helpers). It holds the pins, and is the one list of the project's dependencies (step 7): tool minimums, the Debian image and packages, the shipped font, and a note on the GitHub layer's actions. Tool paths can be overridden (`make PYTHON=py lint`). Recipes call only the tools, with no shell tricks.
  - *Why:* short and standard on Linux, macOS and WSL. The overridable paths let other systems adapt without editing files.
- **Python:** standard library only.
  - *Why:* nothing to install or break beyond Python.
- **Diagrams:** LaTeX with shell escape off and `openin_any=p` (changed in step 11b: LuaTeX's `dvilualatex` with `--safer` and the wiki's sandbox, `site/filters/tikz-sandbox.lua`, since TeX Live 2026 made `openin_any` a no-op), then dvisvgm with glyphs drawn as paths (changed in step 2), and an allowlist check of the SVG. Packages: `amsmath`, `amssymb`, `tikz`, `tikz-cd`. Uses the `article` class with the `pgfsys-dvisvgm` driver, because `standalone.cls` is missing. Diagrams are cached in `.tikz-cache/` by hash.
  - *Why:* researchers already have TeX, and every package and font is available. The two safety settings matter because CI compiles code that contributors wrote.
- **Maths:** MathML (`pandoc --mathml`), with the TeX Gyre Pagella Math font shipped with the site (Latin Modern Math until step 4). Authors still write `$…$` LaTeX. No MathJax, not even as a fallback (changed in step 3).
  - *Why:* no JavaScript or CDN for readers, and screen readers read MathML natively. The font gives TeX-like output, which Windows otherwise lacks.
- **Look:** simple and clean, and readable on any screen. On a phone the page never scrolls sideways, and wide maths, tables and diagrams scroll within their own box. Links are easy to tap. Refined from the prototype's design:
  - larger diagrams,
  - collapsible sidebar sections,
  - a breadcrumb,
  - numbered headings,
  - a dark-mode switch (default: follow the system),
  - ~~citation pop-ups~~ (dropped in step 4: an unnecessary complication),
  - search with snippets,
  - a mobile menu,
  - scheme names in the sidebar that keep their maths,
  - a footer crediting Pandoc.

  *Why:* the maintainer approved the prototype's look and chose these features from what Quarto offered.
- **Pages are `.md` files.** Published URLs do not change.
  - *Why:* `.md` is the standard extension that any tool, and GitHub's editor preview, understands; `.qmd` was Quarto's. GitHub Pages has no redirects, so URLs must stay.
- **Credits:** each page lists its authors from git history, following renames. Every contributor is shown by their GitHub username, linked to their profile; CI looks the usernames up (changed in step 5). Without the lookup, as in local builds or off GitHub, the credits show git names.
  - *Why:* contributors are identified on GitHub by their username, and the lookup is a thin layer: without it, the credits still work on any host.
- **Hosting:** plain static files, deployed with GitHub's own Pages actions (`upload-pages-artifact`, `deploy-pages`).
  - *Why:* no third-party code with write access, and the output can be hosted anywhere.
- **Portable core.** Build, checks and output run anywhere. Everything GitHub-specific is a thin optional layer: Pages deployment, fork previews, PR checks, issue forms, profile links, the run Summary page, Dependabot.
  - *Why:* moving off GitHub should only mean replacing those layers.
- **Upgrades:**
  - Actions are pinned to commit SHAs.
  - Dependabot handles security updates only.
  - Everything else waits for one upgrade window each December, done on a branch with a diff of the output (changed in step 7 from January: contributions open in December). If GitHub retires an action's runtime before December, those pins are updated then.
  - *Why:* nothing changes silently, and security fixes still arrive promptly.
- **External links:** a monthly scheduled job opens one issue listing dead links.
  - *Why:* the home page and the *Progress* sections link to many outside sites, and links rot.
- **Archive:** Software Heritage, with a save request at launch and in each yearly window.
  - *Why:* a permanent copy that outlives any host, with nothing to set up.

**Contributions**

- **Full launch:** corrections, *Progress* entries, new pages, new schemes, and any other improvement.
  - *Why:* there is plenty of open work. 50 listed schemes have no page, and every *Progress* section is `TODO`.
- **Two routes, the local one the main one** (changed 2026-12-17, in step 10b; at first offered as equal options). The guides focus on the local setup, for writing a page or a whole section and for review; the browser is for small changes, fixing an error or adding a *Progress* entry, through *Edit this page*, or *Report an issue*. Contributors use whatever system they're comfortable with; only Debian is tested.
  - *Why:* the browser trial showed each preview takes minutes and review isn't possible online, so writing a page there is impractical. The browser suits readers who spot something and fix or report it, and a fix credits them.
- **Everyone works from a fork.** A first-time contributor's first CI run waits for a maintainer's approval (repository setting `first_time_contributors`).
  - *Why:* no write access to manage. The approval guards CI minutes against throwaway accounts.
- **Previews** are the contributor's own fork Pages site, which needs one-time setup: enable Actions and Pages in the fork. There is no zip artifact. (Changed in step 10b: previews are the contributor's own check, and the PR template no longer asks for the link; maintainers review locally, *Reviewing a PR*.)
  - *Why:* a link opens in any browser and can be pasted into the PR; a zip won't be opened.
- **No claims.** Opening an issue before a bigger change is suggested, not required (changed 2026-12-16, in step 10b), so that two people don't write the same page; small ones go straight to a PR. The *Work on a page* form and the `claimed` label are removed.
  - *Why:* claims add a step and need stale ones chased up. Projects like SageMath discuss bigger changes in an issue instead.
- **Bookkeeping** (`schemes.yml`, `references.bib`, creating a page file) is done by the contributor, or by a maintainer on request. Lint prints a badly formatted bibliography entry exactly as it should be written.
  - *Why:* willing contributors aren't blocked, and others needn't learn it. The printed entry makes layout errors fixable from the browser.
- **No page drafts.** `draft:` is removed, and the three empty draft files are deleted. A page needs at least its Overview; a section not yet written reads exactly `TODO`. (Refined in step 5, and changed in step 10b: `TODO` may stand beside written text.)
  - *Why:* a wiki page is never complete. What matters is that what's there is verified and follows the style.
- ***Progress*** holds bullets only, and anyone may add one. (Changed in step 10b: `TODO` lines may stand beside them.)
  - *Why:* there is no completeness bar. A breaking attack must still be listed.
- **Authorship:**
  - Only humans are authors. CI rejects any `Co-authored-by` line, any "Generated with" line, and bot authors, in PR commits, PR titles and descriptions, and pushes to `main`.
  - The PR template has a responsibility checkbox.
  - A PR with unverified content is closed with the reason; repeats go to the Code of Conduct's enforcement ladder.
  - *Why:* AI may help, but a person is responsible for every statement and cannot hide behind a model.
- **CI results** appear on each run's Summary page: the result (the failing `make` target, if any), every warning line, and the full output, folded (step 7).
  - *Why:* contributors and reviewers shouldn't have to dig through job logs. The run opens on its Summary, one click from the PR's checks.
- **Questions** go in a blank issue.
  - *Why:* nothing extra to set up.

**Documentation**

- **Files:**
  - CONTRIBUTING.md covers process: the two routes, PRs and review, authorship, help, scope, bibliography and list rules.
  - The new STYLE.md says what a scheme page contains, with the page checklist.
  - No external style guide. Sections are referred to by name, not number. Spelling is American throughout.
  - *Why:* process and content rules serve different needs. Names survive reordering. The scheme pages already use American spelling.
- **Outside references, linked at the step that needs them.** *Why:* the guides teach only what is specific to the wiki and point elsewhere for general skills. Many of these come from the maintainer's DRP-NT reading list.
  - GitHub Docs: glossary, editing files, forks, pull requests from a fork, syncing a fork, Pages, *Writing on GitHub*.
  - GitHub Skills: *Introduction to GitHub*.
  - Markdown: Pandoc's manual (the Pandoc's Markdown section) and markdownguide.org.
  - Maths: learnlatex.org, Detexify, the CodeCogs equation editor.
  - Diagrams: tikz.dev, Mathcha, quiver (tikz-cd).
  - Bibliography: doi2bib, and the BibTeX link on ePrint pages.
  - Git, for the local route: Software Carpentry's *git-novice*, GitHub Git Guides, GitHub cheat sheets.
- **Home page:** *Getting Started* keeps its name (changed in step 10b: it was to become *Background*), with prose about the reader, without "you" or repetition. *Contributing* is framed by task.
  - *Why:* this was the original request. The text was repetitive, said "you" throughout, and read like contributing instructions.
- **`CITATION.cff`:** the sole author is "Isogeny-based Cryptography Wiki contributors".
  - *Why:* cite the wiki, not individuals; contributors are already credited on each page.
- **No emoji** anywhere in the site or the repository: pages, guides, templates, tool and CI messages (agreed in step 7).
  - *Why:* keep things simple and accessible. Not enforced by lint: no standard library has emoji data, so review catches them. Arrows such as → and the external-link marker ↗ are kept.
- **Launch gate:** the maintainer's browser trial, a fresh local trial, and branch protection on.
  - *Why:* the guides are proven in real use before the launch is announced.

### Steps

**0. Maintainer machine on Debian 13** (maintainer)

*Why:* the reference platform should be the maintainer's own machine. This also proves the toolchain installs from Debian alone.

1. Push the prototype from the current machine: `git push -u origin prototype-pandoc`.
2. Install a Debian WSL distro. In PowerShell, run `wsl --list --online`, then `wsl --install -d Debian`. Inside it, check that `cat /etc/debian_version` starts with 13. Fallback: if the image is Debian 12, change `bookworm` to `trixie` in `/etc/apt/sources.list*` and run `sudo apt update && sudo apt full-upgrade`.
3. Install the toolchain:
   `sudo apt update && sudo apt install -y git make pandoc python3 texlive-latex-base texlive-latex-recommended texlive-pictures texlive-fonts-recommended dvisvgm tidy gh`
4. Set your Git name and email, run `gh auth login`, clone the repository, and `git fetch origin prototype-pandoc`.

**Done when:** `git switch prototype-pandoc && python3 site/build.py . /tmp/wiki-out` builds 27 pages, and `/tmp/wiki-out/index.html` opens in a browser.

**1. Build system in `site/`**

*Why:* one entry point (`make`) and one machinery folder replace the npm scripts, Quarto's configuration and the scattered `scripts/`.

1. Create `pandoc-build` from `prototype-pandoc`.
2. Lay out `site/`: `template.html`, `css/`, `js/`, `filters/`, `tools/`, `fonts/`, `alpha.csl`, `templates/` (the page templates).
3. Move the Python scripts from `scripts/` to `site/tools/`, and fix how they find the repository root: `wiki.py` computes it from its own location. The old Lua filters and `tikz2svg.mjs` stay in `scripts/` until step 9; the prototype's filters replace them.
4. Add a Makefile with the targets and pins: the `debian:13` image digest (for CI), minimum tool versions, and the versions of the shipped font and of the fallback MathJax. `make preview` builds, then serves `docs/` (gitignored) with `python3 -m http.server`.
5. `build.py` checks tool versions, and says in plain words what is missing.

**Known gaps in the prototype,** fixed in later steps:
- diagrams are too small (step 2);
- sidebar names lose their maths, so `$k$-SIDH` shows as "k-SIDH" (step 4: fixed);
- the breadcrumb, numbering, dark-mode switch and pop-ups are missing (step 4: added).

Search fails when pages are opened straight from disk. That is expected: the preview serves them over HTTP.

**Done when:** `make build` produces the prototype's output in `docs/`, `make lint` passes, and `make preview` serves a working site with search.

**Decided in step 1** (approved 2026-12-14):
- `site/Dockerfile` is deleted: CI installs the Debian packages directly, and Docker is not part of the toolchain.
- `site/build.py` runs only through `make`, which passes it the tool paths and minimum versions.
- Plain `make` builds the site. `make test` runs lint, the Crossref check of changed bibliography entries, the build and the link check, as `npm test` did. `make clean` deletes `docs/` and `.tikz-cache/`.
- Helpers take their arguments in `ARGS='…'`, e.g. `make new-page ARGS='"SeaSign"'`.
- The tools' messages and the page templates name `make` commands, not `npm`.
- `site/README.md` maps the folder; `site/fonts/README.md` says what belongs there.
- Left for later steps:
  - the old paths in `_quarto.yml`, `package.json` and `.github/workflows` (steps 7 and 9; the workflows were rewritten in step 7);
  - the Quarto wording in `fetch_contributors.py` (step 5: the script was replaced);
  - the `scripts/` comment on line 1 of `schemes.yml` (step 9).
- The MathJax fallback is pinned at 4.1.3, the latest release on 2026-12-14. The live site loads version 3.
- The three empty drafts (SeaSign, SQISign, SQIsignHD) are deleted. Links to them in CSI-FiSh, POKÉ and Séta became plain text followed by a visible "(TODO: link)", to be linked again once the pages exist. `grep -rn "TODO: link" schemes` finds them.

**2. Diagrams with TeX**

*Why:* replaces the weakest dependency, node-tikzjax, with the tool contributors already use.

1. Finish `filters/tikz.lua`: the security flags, error messages that name the page and quote the TeX error, and sizing. Diagram text should match body-text size, capped at the column width.
2. Render every diagram from an empty cache.
3. The maintainer compares each diagram on `make preview` with its version on the live site, https://isogeny-crypto.github.io. No screenshots.

**Decided before step 2** (approved 2026-12-14):
- Diagram text is the size of the body text (TeX's 10 pt = 1 em), and no diagram is wider than the column. The cache keeps dvisvgm's output unchanged; the filter sets the size.
- Error messages name the page from the repository root, the diagram's number and its `fig-alt`, and quote the TeX error with the line it points at. dvisvgm failures are reported the same way.
- The safety settings are proved by test diagrams in `site/tests/`, run by `make test`: one tries to read `/etc/passwd`, one tries `\write18`. Both must fail. (Refined in step 2: see below.)

**Done when:** all diagrams build from an empty cache, the safety tests pass, and the maintainer has approved the diagrams.

**Decided in step 2** (approved 2026-12-14):
- **TeX Live only.** `build.py` stops with a plain message if `latex` is not TeX Live's; MiKTeX and other TeX distributions are not supported.
  - *Why:* the safety settings use TeX Live's `-cnf-line`, so they can never be silently lost.
- **Safety settings on the `latex` command in `tikz.lua`** (`-cnf-line=openin_any=p`, `-cnf-line=openout_any=p`, beside `-no-shell-escape`), not in `build.py`'s environment. LaTeX runs inside its own temporary folder.
  - *Why:* the filter is safe however it is called, and the tests run exactly what the build runs.
- **A diagram that tries to run a command fails.** TeX itself only refuses the command and carries on, so the filter stops the build when the log shows `runsystem(`.
  - *Why:* the contributor learns at once, and a second safeguard backs `-no-shell-escape`.
- **Glyphs are drawn as paths** (`dvisvgm --no-fonts`), not embedded fonts.
  - *Why:* embedded fonts need a `<style>` block, and a contributor's TeX can inject one (`\special{dvisvgm:rawdef …}`), including a crafted font. Paths remove that whole class of risk. Cost: about 0.5 MB of diagrams instead of about 0.26 MB, and diagram text cannot be selected.
- **The SVG check is an allowlist,** applied before an SVG is cached and again when it is read from the cache: only `svg`, `g`, `defs`, `path` and `use`, with listed presentation attributes and plain values; `href` only on `<use>`, and only to `#…` in the same diagram; no `<style>`, `<script>`, `<foreignObject>`, animation, event handlers, `url(…)`, character references or comments. The only exceptions are dvisvgm's XML declaration and its "generated by dvisvgm" comment, at the very top.
  - *Why:* the SVG is pasted into the published page, and TeX cannot stop raw SVG, because TikZ itself works through `\special`. Anything not known to be safe fails the build, so a new kind of output is looked at before it is allowed.
- **Each diagram's ids get the prefix `tikzN-`** (N is its number on the page), and its size is set in em (TeX's 10 pt = 1 em; the CSS caps the width at the column).
  - *Why:* inline SVGs share the page; without prefixes, two diagrams on one page (QFESTA) break each other.
- **The tests** (`site/tests/`, `make test-diagrams`, part of `make test`) replace "one tries to read `/etc/passwd`":
  - `files.md`: reading a file outside the diagram's folder (by `\openin` and by `\input`) and writing one (by `\openout`) must fail. The test writes its own file holding a random value (the canary; renamed from "secret" in step 10a) at an absolute path, so it works on every system, and checks the value appears nowhere. For reading, a control compiles without the protection and must succeed, which proves the test can fail.
  - `shell-escape.md`: `\write18` (immediate and at shipout) and piped input must fail, and the command must not run.
  - `svg-check.md`: each forbidden pattern, injected through `\special`, must be rejected with its own message.
  - `good.md`: a `tikz-cd` diagram with `\mathfrak`, and a second diagram on the same page, must build with unique ids, working links and sizes in em. `\mathfrak` builds; once the maintainer has seen it render correctly, STYLE.md needs no restriction on it (step 11).
  - Each protection was removed in turn to check that a test fails without it. Two cannot be caught: without `openout_any=p` or `-no-shell-escape`, TeX Live's own defaults (`openout_any=p`, restricted shell escape) still refuse, and the `runsystem(` check still stops the build.
- **A failed build never blocks the next one.** `build.py` writes a marker file, `.wiki-build`, into the output folder before building, and empties only a folder holding the marker. (It also accepted a folder holding `search.json`, so an old Quarto build in `docs/` could be replaced; removed in step 4, since nobody builds with Quarto any more. Delete such a folder by hand.) `make clean` works after a failed build too.
  - *Why:* a failed diagram is now the usual way a build fails, and the half-written `docs/` it left was refused by both `make build` and `make clean`.
- **The maintainer compared all 14 diagrams with the live site and approved them** (2026-12-15): they fit the window width and work on a phone.
- **Citations link to their bibliography entry** (`-M link-citations=true` in `build.py`), as they did on the Quarto site. Done in step 2 by agreement, although it is not about diagrams. (Step 4's pop-ups were to build on these links; they were dropped.)
- **A reference's title links to its `url` field** (the ePrint, where there is one), never to its DOI. `doi` fields stay in `references.bib` for maintenance. `site/filters/biblinks.lua`, run after citeproc, does this, because Pandoc links the title to the DOI whenever an entry has one.
  - *Why:* the maintainer prefers ePrint links. The DOI links were an unintended side effect of the audit commit (640fb68, 2026-12-11), which added a `doi` to every entry; this also affects the live Quarto site until step 9. Following `url` restores the links from before that commit, keeps the HAL paper's free copy, and lets whoever writes an entry choose its link.
- **References use English terms** (`-M lang=en` in `build.py`): "pp. 19–34", as on the live site, not the CSL's default German "S. 19–34".

**3. Maths as MathML**

*Why:* removes MathJax and the CDNs from every reader's page load.

1. Find `latinmodern-math.otf`, for example with `apt-file search latinmodern-math.otf` on Debian, or in GUST's release. Ship it in `site/fonts/` with its license (the GUST Font License), and record where it came from.
2. Make the build fail on any "Could not convert TeX math" warning.
   Known problem (found in step 2): Pandoc 3.1.11 marks every bracket stretchy (`stretchy="true"`), even without `\left`/`\right`, so `E_0[2^{2a}]` gets tall brackets that crowd their content. Pandoc gives `\left[` and a plain `[` the same markup, so the fix must work from the TeX source. Fix it so that only `\left`/`\right` stretch, as in LaTeX.
3. The maintainer compares the maths-heavy pages on `make preview` with the live site.

Fallback: a pinned copy of MathJax shipped with the site, if the maintainer judges the MathML output not good enough.

**Done when:** every page converts, and the maintainer has approved the maths.

**Decided for step 3** (approved 2026-12-15):
- **Brackets: a filter rewrites each formula's TeX before Pandoc converts it.** `site/filters/maths.lua` writes each plain `(` `)` `[` `]` `|` as `{(}` and so on, which Pandoc marks as not stretchy. It leaves alone the delimiters after `\left`, `\right`, `\middle` and `\big…`; escaped characters; `\sqrt[…]` and `\\[…]`; `\begin{…}` with its options and an array's column spec; `\text{…}` and the other text commands; and comments. The page files are not changed.
  - *Why:* contributors keep writing ordinary LaTeX, and the formulas stay maths for the other filters and for search. Fixing the MathML afterwards would mean matching brackets in the output to those in the source, which breaks easily.
  - Side effect, as in LaTeX: a script after a bracket attaches to the bracket, so in `(p+1)^2` the 2 sits beside the `)` rather than above the whole group.
- **The TeX is kept as written.** Pandoc keeps each formula's TeX in the MathML (for copying and for screen readers); `build.py` removes the filter's braces there.
- **Any Pandoc warning stops the build,** not only maths that cannot be converted. The message names each page. For a formula Pandoc cannot convert, `build.py` converts it again as written and shows Pandoc's warning about that, since Pandoc's first warning quotes the rewritten TeX. Can be relaxed later if it proves annoying.
- **The font is Debian's OTF file, unchanged** (`fonts-lmodern` 2.005-1, font version 1.959), with `GUST-FONT-LICENSE.txt` from the same package; `site/fonts/README.md` records the paths and SHA-256. 734 KB, downloaded only by pages with maths and then cached.
  - *Why:* a byte-for-byte copy is easy to verify and to update, and needs no tool to convert it. A smaller subset would drop the symbols a future page needs.
- **MathJax is removed:** the `MATH=mathjax` switch in `build.py` (it loaded MathJax from a CDN) and the `MATHJAX_VERSION` pin in the Makefile. If the maths is not approved, the pin comes back from git history (step 1).
  - *Why:* the comparison is with the live site, which still uses MathJax, so the switch was not needed, and it was the last path to a CDN.
- **Accessibility:** screen readers read MathML directly (NVDA, JAWS, VoiceOver), and the TeX in each formula's annotation is there as well.
- **Tests:** `site/tests/test_maths.py` (`make test-maths`, part of `make test`). The cases live in the script, because the diagram runner treats every `site/tests/*.md` as a diagram file.
  - Each case and every formula on the site are converted with and without the filter. The filter may change nothing but brackets: the same symbols in the same order and the same structures.
  - The brackets in each case stretch as listed. On each page, the only brackets that stretch are those after `\left`, `\right` and `\middle`, and those of matrices and binomials. Each formula's TeX comes back as written.
  - A control checks that Pandoc alone still makes plain brackets stretch; if a Pandoc upgrade fixes this, the control fails, and the filter may no longer be needed.
  - A formula Pandoc cannot convert stops the build, and the message quotes Pandoc's warning about the formula as written.
  - Switching off each fix in turn (the filter, removing the braces from the TeX, converting failed formulas again) makes a test fail.
- **The maintainer checks the maths** in Edge and Firefox, by spot-checking a few pages chosen at random against the live site.
- **Result of the check (2026-12-15): MathML stays as Pandoc writes it.** The font renders the same in Edge and Firefox, and is a little below MathJax on the live site. The differences seen on BIN-UE:
  - `*` is the keyboard asterisk (`<mi>*</mi>`), so it sits high; MathJax uses the centered `∗` (U+2217);
  - accents such as `\tilde` use combining characters (U+0303), which browsers place off-center;
  - `\setminus` is the keyboard backslash (`<mo>\</mo>`), with no operator spacing; MathJax uses `∖` (U+2216);
  - a lone capital Greek letter such as `\Delta` is slanted; LaTeX sets it upright;
  - maths looks slightly small and thin next to the body text (`math { font-size: 1.05em }`), and `\ldots` looks tight.

  Fixing these meant rewriting Pandoc's MathML in `build.py`, which the maintainer declined.
  - *Why:* every such fix is more code of our own to keep in step with Pandoc. The output is good enough, and a later Pandoc may fix these itself: check them again in each yearly upgrade window.
  - Revisited in step 4: the font changed to TeX Gyre Pagella Math, and `maths.lua` fixes `*` and `\tilde` (and `\setminus`) in the TeX before Pandoc converts it. See *Decided for step 4*.

**4. Page layout features**

*Why:* the features the maintainer chose. They make long pages easy to read and navigate on any screen.

1. Add the features under **Look**, plus a 404 page, `sitemap.xml` and `robots.txt`.
2. Fix what the maintainer noted while checking the maths in step 3 (2026-12-15), against the live site:
   - the left sidebar is too wide;
   - the sidebar has no site title (the title is only in the header strip at the top, which scrolls away; Quarto puts it in the sidebar);
   - there is no dark-mode switch (already under **Look**);
   - the sidebar's order is wrong: `$k$-SIDH` comes first, because titles are sorted with their `$` still in them (`sidebar()` in `build.py`);
   - the home page has no *On this page* list: `build.py` passes `toc=false` for it, while the live site has the list on every page.
3. The maintainer checks desktop and mobile, in light and dark, on `make preview`.

**Done when:** the maintainer approves the layout. Every page has been checked at phone width (390 px), in light and dark. Everything (links, search, menu, switch) works from the keyboard alone, with a visible focus outline.

**Decided for step 4** (approved 2026-12-15):
- **Dark-mode switch: one light/dark button,** as Quarto has: an icon button (`aria-pressed`, labeled "Dark mode"). A page starts by following the system. A choice that differs from the system's is remembered in the browser (`localStorage`); switching back to what the system uses forgets it, so the page follows the system again. A small script in `<head>` applies the choice before the page is drawn. Without JavaScript the page follows the system and the switch is hidden.
  - *Why:* the maintainer found the first version, a text button cycling System → Light → Dark, unclear (changed 2026-12-15). One button is the familiar control, and the default still follows the system.
- **On narrower screens** (where the right-hand column is hidden), *Edit this page* and *Report an issue* come at the end of the page. *On this page* is not shown there.
  - *Why:* contributors on phones and small laptops must still find the contribution links, and step 11 must be able to say where they are. A collapsed *On this page* list under the title was tried and dropped as distracting (2026-12-15).
- **The left sidebar has a fixed width,** with no control to resize or hide it.
  - *Why:* the text column is capped at 46rem for readability, so hiding the sidebar would not widen the text on a wide screen; a resize handle is the kind of feature a documentation generator ships, and more code to keep working.
- **Search matches sections:** each `##` section of each page is a result, shown as "Page › Section" with a snippet in which the terms are marked, and linked to the section's anchor. `build.py` builds the index from the pages it has just written.
  - *Why:* every scheme page has the same sections, so landing at the right one matters on long pages.
- **No citation pop-ups** (changed 2026-12-15). A citation is a plain link to its entry in the reference list.
  - *Why:* the maintainer judged them an unnecessary complication. Built first, they also held links the keyboard could not reach.
- **Browsers: current versions only.** The site is written for current versions of the major browsers, on desktop and mobile, with no fallbacks for older ones. CSS such as `light-dark()` and `100dvh` is used freely.
  - *Why:* readers' browsers update themselves, and running a current browser is the reader's own safety measure; fallbacks are code to maintain for nobody.
- **Colors are written once,** as `light-dark(light, dark)` in `site/css/style.css`; `color-scheme` follows the system, or the switch's choice.
  - *Why:* the first version repeated the dark palette in two blocks that had to be kept identical.
- **Accessibility target: WCAG 2.2, level AA** (agreed 2026-12-15). Step 6's checks test against it, for example 4.5:1 contrast for text.
  - *Why:* the usual standard; the site must work for every reader, on every device.
- **Maths font: TeX Gyre Pagella Math** (Palatino-like), chosen 2026-12-15 after a trial against Latin Modern Math and TeX Gyre Termes Math on the maintainer's preview. An unchanged copy of Debian 13's file, from `fonts-texgyre-math` 20180621-6, under the GUST Font License as before; `site/fonts/README.md` records the path and SHA-256, and `PAGELLA_MATH_VERSION` in the Makefile pins it. 590 KB, against Latin Modern's 720 KB. Diagrams keep TeX's Computer Modern.
  - *Why:* the maintainer found Latin Modern small and thin beside the body text (step 3); Pagella is sturdier on screen. A font cannot change what comes from Pandoc's MathML (`*` set high, accents such as `\tilde` off-center, `\setminus` as a backslash, slanted capital Greek).
- **Maths symbol fixes in `site/filters/maths.lua`** (agreed 2026-12-15), made the same way as the brackets: the filter rewrites the TeX before Pandoc converts it, the page files are unchanged, and `build.py` undoes each rewrite in the TeX kept in the MathML (`REWRITES`), so a copied formula is as written.
  - `*` becomes `{∗}`: the centered asterisk (U+2217), not the keyboard one, which sits high (37 formulas on 7 pages). Not inside `\text{…}` and the other text commands, `\operatorname*`, `\begin{…}`/`\end{…}`, or `\\*`.
  - `\tilde` becomes `\overset{˜}`: the spacing tilde (U+02DC), still marked as an accent, which browsers center; Pandoc writes a combining tilde (U+0303), which they place off-center (13 uses).
  - `\setminus` becomes `{\smallsetminus}`: the set-minus sign (U+2216), not a keyboard backslash (1 use).
  - **Not fixed:** `\hat`, `\check` and the wide accents (`\widehat`, `\widetilde`): no TeX gives Pandoc's MathML a centered accent for them, and rewriting the MathML afterwards was ruled out in step 3. Capital Greek letters stay slanted as Pandoc sets them, and `\ldots` is unchanged: the maintainer judged both fine in Pagella.
  - Tested in `site/tests/test_maths.py`: each fix gives the expected MathML, its TeX comes back as written, and a control fails if Pandoc alone stops needing the fix. *Why:* checked again in each yearly upgrade window.
  - *Why:* the maintainer found the asterisk and tilde placement weird. Rewriting the TeX is the approach already trusted for the brackets; rewriting MathML afterwards is not used.
- **Links that leave the wiki end in ↗** and open in the same tab (agreed 2026-12-15). Screen readers hear "(external)" (CSS alternative text). Links to the wiki's own address are not marked.
  - *Why:* readers see before clicking that a link leaves the wiki. Opening a new tab was considered and not chosen: it takes the choice from the reader, breaks the Back button and disorients screen-reader users, while a Ctrl-click or middle-click opens a tab anyway.
- **Citations are green with a dotted underline** (agreed 2026-12-15), so `[CLMP18]` is told apart from links to pages and sections (blue, solid underline) by more than color, as WCAG requires. Contrast against the page: 5.1:1 (light) and 9.2:1 (dark).
  - *Why:* a citation and a cross-reference looked identical. A different font was considered: monospace reads as code, and small capitals barely change labels that are already capitals.
- **Text size follows the reader's browser setting:** the root size is `106.25%` (17 px at the default 16 px), not a fixed `17px`.
  - *Why:* found in the step 4 audit; a fixed size overrode readers who set larger text.
- **Numbered headings on scheme pages only,** not the home page. *References* is not numbered.
  - *Why:* the home page reads as a landing page.
- **The 404 page has the full layout, with links from the site root (`/`).** Limitation: in a fork's preview, which is served from a subpath, the 404 page has no styling and its links lead to the fork owner's own site. `make preview` shows Python's own 404 page, not ours.
  - *Why:* readers of the live site who reach a dead link get search and the sidebar. Forks are only previews.
- **Site title and switch at the top of the sidebar** on wide screens, with no header strip. On narrow screens a top bar holds the menu button, the title and the switch.
  - *Why:* as Quarto had it; the title no longer scrolls away.
- **Layout tests now:** `site/tests/test_layout.py` (`make test-layout`, part of `make test`) checks the built site, and each check is shown to fail on a broken case.
  - *Why:* regressions such as the sidebar's sort order are easy to bring back and hard to spot.
- **How it was done** (step 4):
  - Headings are numbered by `site/filters/layout.lua`, not Pandoc's `--number-sections`, which counts from level 1 and so numbers a page of `##` sections "0.1", "0.2". The filter puts the number in the heading as Pandoc would, so the table of contents shows it. Anchors are unchanged.
  - The same filter wraps display maths and tables in a box that scrolls sideways on its own (`.scroll`), because browsers do not reliably scroll a `<math>` element itself.
  - The sidebar is sorted by `normalize()` from `site/tools/wiki.py`: maths markup, accents, case and punctuation are ignored, so `$k$-SIDH` sorts under K and Séta under S.
  - Opening the menu does not move focus into it: the menu comes straight after the button, so Tab reaches it next, and focusing the search box would open a phone's keyboard. Escape closes the menu.
  - Search matching ignores accents ("seta" finds Séta). Enter opens the first result; Escape clears the box.
  - Sidebar width: 12.5rem (was 16rem), to be adjusted at the maintainer's review.

**5. Content rules and tools**

*Why:* the contribution rules decided above need the tools to enforce and support them.

1. Remove all `draft` handling. (The three empty drafts were deleted in step 1.)
2. Lint enforces three rules: unwritten sections read `TODO`, the Overview is required, and a misformatted bibliography entry is printed as it should be. Its messages point to STYLE.md and CONTRIBUTING.md section names.
3. Update `new_page` to match.
4. Credits come from git names plus `.mailmap`. GitHub profile links become an optional script, run in CI only.

**Done when:** `make test` passes, and each new lint rule has a failing test case.

**Decided for step 5** (approved 2026-12-15):
- **A section not yet written holds only paragraphs that start with TODO:** `TODO`, or `TODO: …` saying what to write or where to look (for example `TODO: ePrint 2019/1288.`). The same rule applies to every section. This refines *No page drafts*' "reads exactly `TODO`". (Changed in step 10b, *TODO is a marker, not all or nothing*: `TODO` paragraphs may stand beside written ones.)
  - *Why:* the hints on 14 *Progress* sections stay as they are, and they point new contributors to the right papers. Readers see them too, which suits a wiki.
- **The Overview is required:** it may not be `TODO`, and it must cite the scheme's paper. An empty section is an error: write it, or write `TODO`.
- **A written *Progress* holds bullets only** (`-`, `*` or `+`; wrapped lines and nested bullets are fine; changed in step 10b: and `TODO` paragraphs). Lint checks the structure only, not the bullet's wording, which reviewers check.
  - *Why:* this enforces the decision *Progress holds bullets only*. No page had bullets yet, so nothing breaks.
- **`draft:` is gone.** Every page is published as it stands. Lint rejects a `draft:` field, so a page copied from old instructions isn't published without anyone noticing.
- **New pages start with TODO lines saying what to write** (`site/templates/`). Lint fails on a new page until its subtitle and Overview are written; the other sections may keep their TODO.
  - *Why:* a page can be published as soon as it is useful, and nothing needs deleting first.
- **A badly laid out bibliography entry is printed as it should be written,** with "or run `make format`".
- **Lint's messages name the section of the guide to read,** never a number: `(see STYLE.md, "Page structure")`. The names are in `DOCS` in `site/tools/wiki.py`: STYLE.md's *Page structure*, *Math and diagrams*, *Links and citations* and *Progress*; CONTRIBUTING.md's *Adding a scheme*, *Bibliography* and *Home-page lists*. Step 11 writes the guides with these headings.
  - *Why:* the decision *Sections are referred to by name, not number*: names survive reordering.
- **Credits by GitHub username** (changes the *Credits* decision). `build.py` lists each page's authors with `git log --follow`, so step 9's renames keep them. `site/tools/github_profiles.py` (`make profiles`, run in CI) asks GitHub's API, once per author email, which account made that email's latest commit, and writes `.github-profiles.json` (gitignored). With it, each author shows as `@username`, linked to their profile; without it, as their git name. If GitHub can't be reached, the script warns and the build goes on with git names. No `.mailmap` is needed: GitHub maps both of the lead maintainer's git names to one account. `fetch_contributors.py`, written for Quarto, is deleted.
  - *Why:* the maintainer wants every contributor identified by their GitHub username. Looking it up in CI needs nothing from contributors. A `.mailmap` registry would need a line for every new contributor.
- **Lint takes another folder to check** (`python3 site/tools/lint.py ROOT`). `site/tests/test_lint.py` (`make test-lint`, part of `make test`) copies the sources into a temporary folder and breaks one thing per case. Each rule has a case that must fail with its message, and controls that must pass: TODO hints, wrapped and nested bullets, and a new page once written.
- **`tidy` is dropped from the toolchain** (agreed 2026-12-15). Step 6 checks the built HTML with our own standard-library code instead.
  - *Why:* tidy-html5 is unmaintained: its last release was 5.8.0 in July 2021, its last commit was in January 2022, and 244 issues and PRs are open. Its HTML5 rules predate our MathML and SVG, so it would need a file of accepted warnings. The W3C Nu checker is maintained, but it is not packaged in Debian 13 and needs Java (about 199 MB).

**6. Checks**

*Why:* our own code must earn trust through tests, without bringing Node back.

1. **Our own HTML check of every built page,** standard library only: tags balanced and properly nested, no id twice on a page (already in `test_layout.py`), and only known elements outside `<svg>` and `<math>`. Replaces `tidy` (changed in step 5).
2. **Python accessibility checks:** diagram alt text, heading order, landmarks, and the color contrast of the CSS palette (at least 4.5:1 for text).
3. **The internal link check,** adapted to the new build.
4. **The authorship check.** Its core checks commit messages. A GitHub layer adds the PR text and detects bots: author type "Bot", or a login or email ending in `[bot]`.
5. **The external link checker.**

**Done when:** each check passes on the site and fails on a deliberately broken case.

**Decided for step 6** (approved 2026-12-15):
- **Pages are built without raw HTML** (`--from markdown-raw_html-raw_attribute`); HTML a page contains shows as text. The HTML check is the safety net: elements outside `<svg>` and `<math>` must be ones Pandoc's HTML5 writer or the template produce; `<script>` only where the template puts it; no `on…` attributes; `href`/`src` only `http`, `https`, `mailto`, relative or `#…`.
  - *Why:* a page could otherwise publish a `<script>`, `<iframe>`, event handler or `javascript:` link; diagrams were already sandboxed, page text was not. No page uses raw HTML.
- **A diagram without `fig-alt` is a lint error,** not a warning. Lint checks only that it is there and not TODO; whether it is meaningful is for review.
- **One palette for the whole site and every diagram** (agreed 2026-12-15; the maintainer chose accessibility over keeping TeX's color names). Five colors plus black and white, chosen by search for the widest separation: every pair, black included, is at least ΔE 32 apart (CIE 1976) under normal vision and simulated protanopia, deuteranopia and tritanopia (Machado et al. 2009), and each reaches at least 5:1 against the page in light and dark mode. Named by how they look:

  | Name | Light | Dark |
  |---|---|---|
  | `blue` | `#0000ff` | `#c8c8ff` |
  | `teal` | `#007e5e` | `#4baf96` |
  | `brown` | `#642204` | `#ecb79f` |
  | `purple` | `#584072` | `#b8a4cc` |
  | `magenta` | `#aa20ca` | `#f889ff` |

  - The dark value is what the dark-mode filter on diagrams (`invert(0.9) hue-rotate(180deg)`, computed in sRGB as browsers apply filter functions) makes of the light one, so the site and its diagrams show the same colors in both modes.
  - **Diagrams:** the preamble in `tikz.lua` defines these names (`\definecolor`), replacing TeX's. A diagram may use them, black, white, and light tints of them for areas (at most 20%, as in `teal!15`). Any other color, TeX's `red` or `green` included, fails the build with a message listing the palette. Contributors choose from this list (STYLE.md, step 11); the palette itself is the maintainers' design.
  - **The site:** links and the focus outline are `blue`, citations `teal`, the broken-scheme banner `magenta`, search highlights a tint of `blue`. Neutrals (page, text, muted text, lines, panels) are unchanged grays.
  - **Discs:** torsion points `magenta`, solid; quaternion algebra `blue`, striped; group action `teal`, dotted. Each disc is a small SVG drawn by `discs.lua`, with `role="img"` and a label such as "torsion points 50%, quaternion algebra 50%", kept in Windows contrast themes (`forced-color-adjust: none`). An ingredient's color, pattern and label are written once, so adding one is one more entry; the checks require all three.
  - **Diagrams were recoloured** to the palette (the maintainer asked for it): `red` → `magenta`, `orange` → `purple`, `violet` → `teal`, `green` and FESTA's hand-written teal → `teal`, `blue` and `brown` unchanged. Their `fig-alt` texts name the new colors.
  - *Why:* TeX's red (about 4.0:1), brown (3.3:1) and green (3.8:1) were below 4.5:1 for their labels, red, orange and brown are nearly identical with red-green color blindness, and the old disc blue and green were about 2.5:1 against the page. Patterns on the discs make them readable with any color vision, in grayscale and in print. Color must never be the only difference in a diagram (STYLE.md); where it is in an existing one, the session lists it for the maintainers.
- **Diagram colors must survive the build.** Cause: dvisvgm 3.4.4's `collapse-groups` optimizer, with `--no-fonts`, drops the color of text colored inside maths; `tikz.lua` now runs `--optimize=all,-collapse-groups`. In our build, `\color` inside maths in a TikZ node was lost: POKÉ's orange, blue and violet labels came out black (its cached SVG held only black, red and brown), while the live Quarto site shows them. Fixed in step 6, with a test, a check that every color a diagram's source names appears in its SVG, and a one-off comparison of every diagram's colors with the live site (fetched once, with the maintainer's approval).
- **Search, scroll boxes and controls** (WCAG 4.1.3, 2.1.1, 1.4.11, 1.4.3):
  - search results are announced by a hidden `role="status"` element ("8 results", "No results");
  - `site.js` makes a scroll box that actually overflows reachable by keyboard (`tabindex="0"`, `role="region"`, labeled "Wide formula" or "Wide table"), recomputed on resize, since Safari does not do so itself;
  - the search box's border uses `--muted` (at least 3:1), and its placeholder is `--muted` too, both in the contrast table.
- **Diagram text drawn as paths is acceptable:** `fig-alt` is its text alternative (1.1.1), and the visual form of a mathematical diagram is essential (1.4.5). What remains is convenience: a label can't be copied, and find-in-page doesn't find it.
- **Accessibility rules live in STYLE.md** (step 11), not on the home page, which stays about isogenies and cryptography. No accessibility statement.
- **A manual accessibility checklist** goes into MAINTAINING.md, run in step 10 and in each yearly window: keyboard only; NVDA with Firefox and Narrator with Edge; 320 px width and 400% zoom; a Windows contrast theme; Edge's colour-blindness emulation (DevTools → Rendering); target sizes (24 × 24 px, WCAG 2.5.8).
  - *Why:* automated checks find only part of accessibility problems.
- **Authorship check:** a line starting `Co-authored-by:` (any case) fails, and so does a line starting "Generated with" (ignoring emoji and punctuation before it).
- **No co-authored PRs.** Every commit in a PR is by the person who opened it. Maintainers never change a contributor's PR: they ask for changes, or close it. So GitHub never adds `Co-authored-by:` lines when squashing.
  - CI tells by GitHub account, not by email: each PR commit's email must belong to the PR author's account, as GitHub's API reports it. This copes with one person using several emails. A commit from an email linked to no account fails, with a message saying how to link it in GitHub's settings.
- **Dependabot is exempt** from the bot-author rule, for changes confined to `.github/` only.
  - *Why:* security updates (step 13) must merge; they touch no content and no page credits.
- **External links:** 404, 410, a name that doesn't resolve or a refused connection is dead and fails the check. 401, 403, 429, 5xx and timeouts are listed separately as "could not check", without failing.
  - *Why:* many sites (YouTube, Cloudflare, publishers) block automated checks; counting them as dead would raise false alarms every month.
- **`make test` runs the authorship check** on `origin/main..HEAD`, as `verify-changed` does, so contributors learn before pushing.
- **How it was done** (step 6):
  - New checks, each run by `make test` and each shown to fail on a broken case: `test_links.py` (with `check_links.py` rewritten: assets, fonts, `search.json`, links left at `.qmd`, `url(#…)`), `test_html.py`, `test_accessibility.py`, `test_authorship.py`, `test_external.py` (a local web server, no internet). `make check-external` needs the internet and is not in `make test`; step 7's monthly job runs it.
  - The HTML check allows the `style` values Pandoc writes itself: column widths (`::: {.column width="50%"}`, table columns) and cell alignment (tables, MathML). Any other `style` fails.
  - **Seta's diagram had no `fig-alt`**: it is indented in a list, and lint looked only for diagrams at the start of a line, so the launch checklist's "every diagram has `fig-alt`" was not true. Lint now finds indented diagrams, and a header's braces inside quotes no longer cut it short. The session drafted Seta's `fig-alt` from the TikZ source, for the maintainers to check against the paper.
  - The accessibility check found search highlights in snippets at 3.94:1 (muted text on the highlight); highlighted words now use the text color.
  - The color search (2026-12-15): darkened Okabe–Ito colors, TeX's names kept, left red and orange nearly identical with red-green color blindness (ΔE 3–4); keeping each name's hue gave at best ΔE 27 for five colors. Dropping the names gave ΔE 32.6, which the maintainer preferred. The search was a one-off; `test_accessibility.py` checks the result.
  - The `fig-alt` texts of recoloured diagrams were updated by word (`red` → `magenta`, and so on); the page text never mentions diagram colors.
  - **A diagram's text alternative is not shown on hover** (decided 2026-12-15): it stays an `aria-label`, read by assistive technology only. A `title` tooltip (mouse only) and a visible *Description* toggle were considered and not chosen.
  - **First external link check** (2026-12-15): 76 links, none dead. Two answered HTTP 403 to the automated visit (the archived ePrint 2011/506 on SIDH, the BIRS workshop on the home page); the maintainer opened both in a browser, and they work.

**7. CI and deployment**

*Why:* CI must run the new build on the reference platform, with GitHub's parts kept thin and replaceable.

Rewrite `.github/workflows/`:

- **Triggers:** pushes to any branch, PRs, a monthly schedule, and manual runs.
- **Build:** the pinned `debian:13` container, apt packages, `make test`.
  - Check out the full history (`fetch-depth: 0`): the credits come from it, and a shallow clone credits only each page's last author.
  - Run `make profiles` before the build, with `GITHUB_TOKEN`, so the credits show GitHub usernames.
- **Deploy:**
  - To the org's Pages from `main` only.
  - In a fork, every push deploys to that fork's own Pages.
  - Verify whether the `github-pages` environment only lets the default branch deploy. If so, the fork setup in step 10 adds: *Settings → Environments → github-pages → allow all branches*.
- **Authorship:** a separate job, also run when a PR's description is edited.
- **Summary page:** lint results and bibliography advice.
- ~~**Windows and macOS build**~~ (dropped in step 7: see below).
- **Monthly external-link job.**
- **Pins and Dependabot:**
  - Actions are pinned to SHAs.
  - `.github/dependabot.yml` turns version updates off for GitHub Actions (`open-pull-requests-limit: 0`).
  - Security updates are a repository setting, switched on in step 13.

**Done when:** pushes to `pandoc-build` build green, and the maintainer's own fork publishes a preview from a test branch.

**Decided for step 7** (approved 2026-12-15):
- **Three workflows,** each running in the pinned Debian container on GitHub's `ubuntu-latest` machine. `deploy.yml` is deleted.
  - `build.yml`: every push and PR, and manual runs. Installs the packages (`git` first, or `actions/checkout` downloads the files without history), checks out the full history, runs `make profiles` and `make test`, then writes the Summary page. Publishes from `main` in isogeny-crypto/isogeny-crypto.github.io, and from every push in a fork (`github.event.repository.fork`); never from a PR. A newer push cancels a PR's running build; deployments run one at a time and are never canceled.
  - `authorship.yml`: every push, and PRs when opened, updated, reopened or edited. Runs `site/tools/github_authorship.py`. A separate file so that editing a description doesn't rebuild the site.
  - `links.yml`: 06:00 UTC on the 1st of each month, and manual runs. Builds, runs `make check-external`, and if a link is dead opens one issue labeled `error`, titled "Dead links, <month year>", listing the dead links and those that could not be checked (`gh` from Debian). The schedule runs only in the org's repository.
  - *Why three:* each has its own triggers, and a file per job keeps each one short.
- **The container is the build's platform; the machine is only its host.** GitHub offers only Ubuntu, Windows and macOS machines; a self-hosted Debian machine was ruled out (a server to patch, running strangers' PR code). `ubuntu-latest` is not pinned: nothing of ours runs on it, and pinned labels are retired by GitHub.
  - *Why:* the same Debian packages as the maintainer's machine, changed only when the digest is. The container is also what moves: GitLab CI and Forgejo Actions run jobs in a container image, so a move rewrites only the workflow wrapping. The old CI ran on GitHub's Ubuntu image directly, which moved to 26.04 unannounced and changes its preinstalled software weekly.
- **The Makefile is the one list of dependencies.** It gains `DEBIAN_PACKAGES` (the toolchain) and `DEBIAN_PACKAGES_GITHUB` (`gh`, for the link job), beside `DEBIAN_IMAGE`. The workflows hold copies, since a workflow can't read the Makefile; `site/tests/test_workflows.py` (`make test-workflows`, part of `make test`) checks that every image is `DEBIAN_IMAGE`, every installed package is listed, and `build.yml` installs exactly `DEBIAN_PACKAGES`. Each check is shown to fail on a broken copy.
  - *Why:* one place shows everything the project depends on; the copies can't drift unnoticed. Reading the Makefile from an extra first job was considered: harder to read, and more GitHub-specific machinery.
- **The Summary page** is written by a few lines of shell at the end of `build.yml`, run even when the checks fail: "All checks passed" or "Failed: <target>" (from make's last line), every "warning:" line, and the full output, folded. No new script. `make test` runs as one step.
  - *Why:* logs are readable but hard to reach; the run opens on its Summary. Splitting `make test` into one step per check was considered and dropped: make's last line already names the failing check.
- **A Crossref difference is a warning, never a failure.** `verify_bib.py --changed` (`make test`, CI) prints `verify_bib: warning: <keys> differ from Crossref; the reviewer decides` and exits 0; the reviewer can still ask for a fix. Without `--changed` it still exits 1.
  - *Why:* an entry and Crossref can differ for good reasons (an ePrint title), so a blocking check would stop contributors for no fault of theirs.
- **No diagram cache in CI.** All 14 diagrams build in a few seconds.
  - *Why:* one action fewer, and no cache that PRs write to.
- **No Windows or macOS CI job** (changes the *Reference platform* decision). Step 8 becomes an audit for portability and maintainability instead.
- **Actions,** pinned to SHAs read from GitHub on 2026-12-15: `actions/checkout` v7.0.1, `actions/upload-pages-artifact` v5.0.0, `actions/deploy-pages` v5.0.1. All are GitHub's own; none is third-party. `upload-pages-artifact` leaves out hidden files, so the build's `.wiki-build` marker isn't published.
- **Permissions:** `contents: read` for every job; `pages: write` and `id-token: write` for the deploy job only; `pull-requests: read` for authorship; `issues: write` for the link job. No secrets.
- **The `github-pages` environment** (checked 2026-12-15; corrected the same day): with "GitHub Actions" as the Pages source, GitHub protects the environment "by default" (`actions/deploy-pages` README), letting only the default branch deploy. A first reading of GitHub's docs had concluded there was no rule; that was wrong. So a fork's preview from any branch but `main` is refused until the fork allows it: *Settings → Environments → github-pages → Deployment branches and tags → No restriction*. Step 10's fork setup includes it. Confirmed in the maintainer's fork (2026-12-15): with the environment deleted and the Pages source set to "GitHub Actions" again, GitHub recreated `github-pages` at once with one deployment branch rule, `main` (API: `custom_branch_policies: true`, branch policy `main`). So the setting is needed in every fork. In the org's repository the default is what we want: step 13 checks it is `main` only.
- **Scheduled workflows** are switched off by GitHub in a public repository after 60 days with no activity, and in forks by default. If the monthly job stops, switch it on again in the *Actions* tab.
- **How it was done** (step 7):
  - The first CI run failed in `make profiles`: git refused the checkout ("dubious ownership"), because `actions/checkout` marks the folder as safe only in a temporary git configuration, and in the container the folder belongs to another user. Each workflow now runs `git config --global --add safe.directory "$GITHUB_WORKSPACE"` after the checkout.
  - For step 8: `git()` in `site/build.py` ignores git's errors, so a build where git fails publishes pages without credits and says nothing. It should stop with a message instead.
- **Result** (2026-12-15): pushes to `pandoc-build` build green (run 49494611012; deploy skipped, as intended). The maintainer's fork published a preview from the branch `step7-test` (run 49496324557, build and deploy green) at https://gkorpal.github.io/isogeny-crypto.github.io/: the pages, stylesheet, script, search index and diagrams are served, links work under the fork's subpath, and the credits show `@gkorpal`.
- **Checked before the second push** (2026-12-15), from each action's README, source and open issues:
  - `upload-pages-artifact` runs in the container: it needs GNU `tar` and `sh`, both in Debian, and writes to `$RUNNER_TEMP`, which points inside the container. An open issue (#20, 2022) reported container paths going wrong in an older version, before the runner's fix; not reproduced since, so the fork test is the proof.
  - `deploy-pages` runs on the host, needs `pages: write` and `id-token: write`, and the `github-pages` environment (above).
  - `gh` 2.46.0 from Debian 13 reads `GH_REPO` and `GH_TOKEN`, and has `--title`, `--label` and `--body-file`. The `error` label exists.
  - The link job can't be tried before step 9: GitHub starts a workflow by hand only once its file is on the default branch. Step 9 runs it by hand (*Actions → External links → Run workflow*) after the switch-over.
- **Not yet confirmed:** GitHub's docs say the `pull_request` event's payload "is empty for … pull requests that come from forked repositories". `github_authorship.py` reads the PR from that payload. The first PR from a fork (step 10b) shows whether it works; if not, the script must fetch the PR from the API.

**8. Portability and maintainability**

*Why:* other systems must keep working without maintainers testing them, and the wiki must be able to leave Debian or GitHub. A maintainer must be able to understand and change every file. Later effort should go into content, not machinery.

1. **Portability audit** of `site/`, the Makefile and the workflows: shell calls, path separators, encodings, and anything that assumes Debian or GitHub. Each such assumption is removed, or kept in one named place.
2. **Maintainability audit** of every file we wrote, against the maintainer defined below:
   - every file opens by saying what it does and why;
   - no dead or duplicated code, nothing clever where plain code does;
   - each test shows what it protects;
   - sizes: the build and its tests are about 6,900 lines (2026-12-15), against the prototype's 430.
3. **Keep or cut:** every feature and check, listed with what it costs to maintain and what it protects. The maintainer decides each one.
4. README lists the `make` variables.

The maintainer, as these audits assume: someone with experience, who knows the project's requirements (Linux, LaTeX, Pandoc, Python), reads documentation, and may ask AI for help.

**Done when:** both audits are done, the keep-or-cut list is decided, `make test` passes, and README lists the `make` variables.

**Decided for step 8** (agreed 2026-12-15, in step 7's discussion):
- **Languages stay as they are:** Lua for the Pandoc filters, Python for the tools.
  - *Why:* Lua is Pandoc's built-in filter language and works on the document directly. Python's standard library covers what the tools need (HTML parsing, web requests, JSON, running programs, the preview server). Python filters would need our own code to read Pandoc's document format; Lua alone has no HTML parser, proper web requests or web server.
- **Modular:** each tool does one job behind a `make` command, so any part can be replaced, and a move off Debian or GitHub touches only the layer concerned.

**Decided in step 8** (approved 2026-12-15):
- **No history in the code or in the permanent docs** (`site/`, the Makefile, the workflows, the page templates): they say what things are and why, never what they used to be. Git keeps the history, and this plan its own until step 13. Dates that record when a pin or a fact was checked stay. References to "MAINTAINING.md, step N" in the code are gone, since this plan is deleted at launch.
- **Portability fixes:**
  - Pandoc's, git's and LaTeX's output is read as UTF-8 (`encoding="utf-8"`): on native Windows Python's default is the system code page, which garbles titles such as POKÉ. `test_lint.py` keeps `text=True`: it runs Python, which writes in the system encoding.
  - `schemes.lua` turns `\` into `/` before matching a page's path: on native Windows the broken banners were lost.
  - A failing git stops the build with a message, instead of publishing pages without credits.
  - `GIT` is defined once, in `site/tools/wiki.py`, and used everywhere (`lint.py` and `verify_bib.py` called `git`).
  - The Makefile needs GNU make 3.81 or later (macOS ships 3.81): read against its manual, not tried. (Tried in step 11b: macOS's 3.81 passes `make test`.)
- **The site's and repository's addresses are written once:** `SITE_URL`, `REPO` and `REPO_URL` in `site/tools/wiki.py`. The template takes `$site-url$`; `style.css`'s rule for links that leave the wiki keeps the literal address, with a comment. The one change to the built pages: the footer's link now ends in `/`.
- **Duplication removed:** frontmatter parsing (`wiki.frontmatter`), the palette (the preamble in `tikz.lua` is its only list), the Dependabot path rule, brace stripping, and restoring each formula's TeX. Dead code removed: `format_bib.py --check`.
- **The color checks have their own file,** `site/tests/test_colors.py` (`make test-colors`, no build needed), which opens by saying in plain words what each check means and how to change a color; each formula cites its source. `test_accessibility.py` keeps the checks of the built pages.
- **Test diagrams live in `site/tests/diagrams/`;** the test fails if it finds none.
- `site/README.md` credits `alpha.csl` (the Zotero Style Repository's DIN 1505-2 alphanumeric style, CC BY-SA 3.0). `template.html` opens with Pandoc template comments (`$--`), which are left out of the pages. `.gitattributes` marks `*.otf` as binary; `*.woff` is gone.
- **README.md is rewritten** as the build reference: requirements, commands, `make` variables, layout, how a build works, CI, troubleshooting. Step 11 adds the install routes.
- **Keep or cut:** 38 features and checks were listed with their cost. Cut: `make reading-list` (a one-off). Kept with its reason now in `lint.py`: the warning when a page names Couveignes or Rostovtsev–Stolbunov without linking their ePrints (the unpublished preprints that started the field, which are not scheme papers). Everything else is kept as it is.
- **Home page:** its HTML comment about `schemes.yml` showed as text in the new build (pages are built without raw HTML since step 6); it is deleted, and lint now rejects `<!--` in `index.qmd` as in scheme pages.
- **American spelling in the code too** (extends *Spelling is American throughout*): names, messages and comments in `site/`, the Makefile and `.github/` (`color`, `gray`, `labeled`, ...), and the file names `test_colors.py` and `diagrams/colors.md`. `alpha.csl` and the font's license file are others' and keep their text; the earlier parts of this plan keep theirs until step 13.
- **Left for later:** native Windows make may run recipes in `cmd`, where `ARGS='…'` quoting differs (step 11's untested route). `.github/dependabot.yml` points to the *Upgrades* decision, which step 13 must keep as a permanent section. `.gitattributes` still lists `*.pdf` and `*.png`, which the repository doesn't have.
- **Result:** `make test` passes. The build and its tests were 7,322 lines and are 7,298. The output is unchanged but for the footer's link.

**9. Switch over**

*Why:* switch in one step, with every URL unchanged, so links to the wiki from elsewhere keep working. From this step on, the new build is the only one, so its principles are written into the files that remain after this plan is deleted.

1. **Rename** `index.qmd`, the scheme pages and the page templates (`site/templates/*.qmd`) to `.md`, and update the cross-links, filters and lint. Also:
   - drop `.qmd` from what `site/filters/links.lua` and `site/tools/check_links.py` accept, so a link still written to a `.qmd` page fails the check;
   - change every mention of `.qmd` in comments, docstrings and messages (`grep -rn qmd site Makefile README.md` finds them);
   - lint rejects any `.qmd` file in the repository, with "rename it to `.md`", and `test_lint.py` has a case for it.

   The session stops after the renames, and the maintainer commits them on their own. Afterwards, every page's credits must match those of a build from before the step.
2. **Remove what was only for Quarto or Node:**
   - `_quarto.yml`, `package.json`, `package-lock.json`;
   - what remains of `scripts/`, and `templates/` and `assets/` (nothing in the new build uses them);
   - Quarto-only metadata, such as `date-modified: ""` in the index;
   - `.gitignore`'s Quarto and Node entries (`/_site/`, `/.quarto/`, `/.contributors/`, `**/*.quarto_ipynb`, `node_modules/`) and its header's "regenerated by `quarto render`";
   - the Quarto folder names in the fallback file walk of `site/tools/lint.py` (`node_modules`, `_site`, `.quarto`, `.contributors`);
   - the `scripts/` comment on line 1 of `schemes.yml`.
3. **Fix the phone menu without JavaScript.** On a narrow screen without JavaScript, the list of pages is shown, and the Menu button appears only once `site/js/site.js` runs. This makes the opening claim of `site.js`, "The pages work without it", true. `test_layout.py` has a case for it.
4. **Print CI's package sources.** `build.yml` prints the image's apt sources before installing. If the first run's log shows Debian's security archive, *Secure* says that CI's packages come with Debian's security fixes; if not, the session reports back first.
5. **Write the principles** (see *Decided for step 9*):
   - the content principles in CONTRIBUTING.md, as a *Principles* section before section 1, replacing its opening paragraph;
   - the system principles in README.md, as a *Principles* section before *Requirements*;
   - on the home page, only the first sentence of *Contributing* changes.
6. **Update MAINTAINING.md:**
   - its opening line points to both *Principles* sections;
   - the plan's *Goal*: "After launch, only content should change" becomes "After launch, the focus is content; the system changes rarely and deliberately";
   - the *Roadmap*: "every change goes through a PR" becomes "every contributor's change goes through a PR";
   - *Repository settings*: *Pages → Source* becomes "GitHub Actions";
   - step 10 and the accessibility checklist: test screen readers with MathML (NVDA, JAWS if available, VoiceOver, Narrator), and record the results;
   - step 11: its heading test also checks the *Principles* headings, and its brief gets the home-page notes below.
7. **Compare URLs.** Fetch the live site's `sitemap.xml` once and compare it with `docs/sitemap.xml`. They must be identical.
8. **Keep the Quarto site as a backup:** the tag `quarto-final` on `main`'s last commit, and the `gh-pages` branch, kept until step 13. To roll back: point `main` back to `quarto-final`, and set *Settings → Pages → Source* back to the `gh-pages` branch.
9. **Switch** (maintainer): right before merging, set *Settings → Pages → Source* to "GitHub Actions". Then fast-forward `main` to `pandoc-build`, which is the same as swapping the branches since `main` hasn't changed, and check the live site.
10. **Run the monthly link job once by hand** (*Actions → External links → Run workflow*): it can't run before its file is on `main` (step 7).

**Files:**
- **Renamed:** `index.qmd`, `schemes/*/*.qmd` (26 pages), `site/templates/*.qmd`.
- **Changed:** `site/filters/links.lua`, `schemes.lua`, `discs.lua`; `site/tools/lint.py`, `check_links.py`, `new_page.py`; `site/build.py`; `site/template.html`, `site/css/style.css`, `site/js/site.js`; `site/tests/test_lint.py`, `test_links.py`, `test_layout.py`, `test_authorship.py`; `.github/workflows/build.yml`; `schemes.yml`, `.gitignore`, `README.md`, `CONTRIBUTING.md`, `MAINTAINING.md`.
- **Deleted:** `_quarto.yml`, `package.json`, `package-lock.json`, `scripts/`, `templates/`, `assets/`.

**Commands the session runs:** `grep`, `make build` (before and after the renames, to compare credits), `make test`, and one fetch of the live `sitemap.xml`.

**Done when:**
- the live site is served by the new build, and every old URL still works;
- every page's credits are unchanged;
- the phone menu works without JavaScript;
- CI's package sources are known;
- the maintainer has reviewed the site visually and approved the principles.

**Decided for step 9** (agreed 2026-12-16):
- **The principles are written down permanently, by audience:** content principles in CONTRIBUTING.md, system principles in README.md. Each is an aim, backed by what the wiki controls, with no promise about what it doesn't.
  - *Why:* until now they lived only in this plan, which step 13 deletes. The wiki relies on tools and a host it doesn't own, so it can't guarantee what they do.
- **Content principles:**
  1. **Open to humans.** Humans interested in isogeny-based cryptography are welcome to contribute, with or without AI assistance. A free GitHub account is needed to contribute.
  2. **Humans are responsible.** Each contributor checks what they write and takes responsibility for it. Contributors' changes go through a pull request, reviewed by a maintainer before it's merged. Neither can catch everything, so readers are asked to report errors.
  3. **One paper per scheme.** A scheme is listed once its paper is published at a conference or in a journal: a baseline that screens out unsound proposals, not a proof that the paper is right. Everything on a page except *Progress* comes from that paper, which the page cites. *Progress* records what came later (attacks, fixes, errata, implementations), each with a link to its source.
  4. **Linked and compared.** Pages link to the other schemes they build on, differ from or break, and compare with them, so a reader can move through the field as in any wiki. A page links to the other scheme's page rather than citing its paper.
  5. **Useful before complete.** What is written has been checked by its contributor; what isn't written yet says `TODO`.
  6. **A faithful record.** Broken schemes stay, marked by a banner; attacks are recorded in *Progress*.
  7. **Written to be understood.** Clear, correct prose. Diagrams in TikZ, each with a text description, using the shared palette, with color never the only difference.
  8. **Free to reuse.** CC BY 4.0. Cite the wiki; each page credits its contributors from the git history.
- **System principles,** opening: "The aim is information that stays available and readable for years with little upkeep. The wiki relies on tools and a host it doesn't own, so these are aims, backed by the choices it does control."
  1. **Stable.**
     - The wiki is built with community-maintained free and open-source tools (Pandoc, TeX Live, Python, GNU make and Git), as packaged in Debian stable, which changes them only for security and serious bugs.
     - CI runs in a Debian image pinned by digest, and the maths font and GitHub's actions are pinned exactly.
     - Upgrades are planned once a year, in December, and checked by a diff of the output.
     - A page's address comes from its scheme's name and list, and lint enforces the naming rules, so the address changes only if the name, the list or the host does.
  2. **Modular and evolving.**
     - Each tool does one job behind a `make` command, so any part can be replaced: a tool, a filter, or the host.
     - New versions of the tools arrive with Debian stable releases and are taken up in the yearly window, so the wiki neither gets stuck in time nor sits on the bleeding edge.
  3. **Maintainable.**
     - Our own code is a thin layer: Lua filters, Python tools using only the standard library, an HTML template, CSS and a little JavaScript.
     - It's plain rather than clever, every file says what it does and why, and each check is shown to fail on a broken case before it's relied on.
     - AI helped write it, but the maintainers are responsible for making sure the site works as it should: a site made for people is the responsibility of people.
  4. **Secure.**
     - For readers: pages run only the site's own small script, load nothing from other sites (no CDN, no tracking), and store nothing but the reader's light or dark choice, in their own browser.
     - Pages work without JavaScript: maths is MathML, not drawn by a script.
     - For the build: contributor input is untrusted. TeX runs sandboxed, pages can't contain raw HTML, and diagrams pass an allowlist.
     - For CI: only GitHub's own actions, pinned, with the fewest permissions and no configured secrets.
  5. **Accessible.**
     - The target is WCAG 2.2 AA: automated checks test part of it, and a manual checklist, run once a year, covers the rest.
     - Maths is MathML, with each formula's TeX kept alongside it, and every diagram has a text description.
     - Text follows the reader's size setting, nothing scrolls sideways on a phone except wide formulas, tables and diagrams, and everything works from the keyboard.
     - The palette reaches at least 5:1 contrast and is chosen to stay distinct under the three common forms of color blindness.
- **Checked before writing them** (2026-12-16): the built site loads nothing from other domains; its only scripts are `site.js` and the theme line in the template; pages are read without raw HTML (`READER` in `build.py`); `tikz.lua` passes the sandbox flags; the workflows use no `secrets.` and only the permissions listed in step 7; every scheme page cites only its own paper, and 24 of the 26 link to other schemes' pages. Left out because unverified or not yet true: that screen readers read MathML (step 10b tests it), Debian security fixes in CI (item 4), Dependabot (switched on in step 13).
- **Pandoc counts as community-maintained.** Its creator leads it, and many contributors maintain it. *Why:* for what the wiki needs (citations, TeX maths to MathML, filters), it is the best available, as this plan's findings show.
- **The home page changes in one sentence only.** The subtitle and opening paragraph stay. The first sentence of *Contributing* becomes:
  > This wiki is maintained by the **isogeny-crypto** organization. Humans interested in isogeny-based cryptography are welcome to contribute, with or without AI assistance; a free GitHub account is all it takes to start. Each contributor checks their work and takes responsibility for it.

  An exception to *No new content until launch*: it describes the wiki, not a scheme. "Humans", not "anyone": an AI agent or a bot is not a contributor.
- **CONTRIBUTING.md's opening paragraph is replaced by the *Principles* section.** Its line "These rules apply to every contributor, human or AI" goes against *Open to humans*.
- **Maintainers may push directly; contributors go through a PR.** Both run the same checks.
- **Addresses stay stable through naming rules, not redirects.** Lint already ties each file name to its scheme's name and list. If the wiki moves host, the move is announced. *Why:* simple; a redirect mechanism is more to maintain for a move that may never happen.
- **Later steps keep the principles:** step 11 rewrites CONTRIBUTING.md around its *Principles* section, keeps the home page's new sentence as the first point of *Contributing*, links STYLE.md to the principles, and checks the *Principles* headings in its heading test. Step 13.6 moves a decision into a permanent section only if it serves a principle.
- **Added to step 11's brief** (home page, for readers):
  - the opening paragraph says what the site claims to be, not what a reader will find, and "open-source" is an odd word for writing under CC BY: revisit it with the maintainer;
  - nothing explains how to read the scheme list: that an unlinked name has no page yet, and that a range such as "(2011–2022)" means published, then broken. Add one line under the legend;
  - *Contributing* doesn't say where *Report an issue* and *Edit this page* sit on a page, and its only link leads to a guide that starts with command-line setup.
- **A leftover `.qmd` file is a lint error.** *Why:* a page written from the old instructions would otherwise go unbuilt without anyone noticing. Lint rejects `draft:` for the same reason.
- **The renames are committed on their own.** *Why:* the credits come from `git log --follow`, which relies on git seeing each file as a rename.
- **Without JavaScript, the search box is hidden** (agreed 2026-12-16, while doing the step), as the phone menu's button is: it would show and do nothing. Both use CSS media queries, `(scripting: none)` and `(scripting: enabled)`, so pages don't flash on load; `test_layout.py` checks both (`menu`, `search box`). A browser without the `scripting` feature shows the sidebar and the search box, as before.
- **Diagram symbols match the text** (agreed 2026-12-16, while doing the step; symbols only, not typos, which wait for the content checks). CSIGamal, SiGamal and SimS used `\mathrm{a}`, `\mathrm{b}` for the ideals, a workaround from node-tikzjax, which couldn't draw `\mathfrak`; they now use `\mathfrak{a}`, `\mathfrak{b}` as the text does. SimS's `DLP` is upright (`\mathrm{DLP}`), and Séta's diagram uses `\hat{\phi}` as its text does. CONTRIBUTING.md's "use `\mathrm`, not `\mathfrak`" is gone. Three differences that need the paper are left for the human text-quality check, not marked in the pages: SiGamal's scalar $[\mu]$ against the text's $2\mu + 1$, SimS's $m'$ against the text's $M'$, and QFESTA's $\psi_1$, $\psi_2$, which the text doesn't define. Prime placement (`P_3'` against `P'_3`) renders the same in TeX and is left alone.
- **"Modified" dates are left as they are** (agreed 2026-12-16): every page shows the date of this step's rename and link edits, since the date is the last commit that touched the file.
- **How it was done** (step 9): the rename commit (`3b98bb4`) holds 29 renames at 100% similarity; afterwards every page's history was one commit longer with the same first commit, and its credits unchanged. The live `sitemap.xml` and the new one list the same 27 URLs (checked 2026-12-16).
- **CI's package sources** (run 49538557413, 2026-12-16): `deb.debian.org`, suites `trixie`, `trixie-updates` and `trixie-security`; the snapshot addresses in the image's sources are comments. So each run installs the tools with Debian's latest security fixes, and *Secure* in README.md says so. Packages already in the image that the tools don't pull in stay at the pinned digest: CI runs no `apt-get upgrade`.

**10a. Threat model and code audit**

*Why:* contributors arrive with the trial in step 10b. The system they meet should already follow each language's current practice and fail safely, so that the trial finds problems in the route, not in the code, and nobody is caught in a loop of fixes once others contribute. The threat model comes first, so that the audit's priorities follow from what needs protecting.

0. **Threat model:** `SECURITY.md` at the root says how to report a vulnerability privately, then what the wiki protects, who might attack it, and each entry point with its defenses. The maintainer switches on private vulnerability reporting (*Settings → Code security → Private vulnerability reporting*). The session drafts it; the maintainer approves it before any code changes.
1. **Checks and style,** with the tools and pins approved below:
   - the Makefile: `DEBIAN_PACKAGES_CODE`; `make lint-code` (run by CI; `make test` skips it with a note where the tools are missing); `make format-code` (black); `make lint-extra` (Biome, actionlint with shellcheck, zizmor; not run by CI), with each tool's version and SHA-256;
   - `build.yml` installs `DEBIAN_PACKAGES_CODE` and runs `make lint-code`; `test_workflows.py` checks it;
   - `.editorconfig`, and `.git-blame-ignore-revs` naming the reformat commit;
   - Python: black at 88, flake8 at 88 (black-compatible), `mypy --strict` with type hints throughout, bandit;
   - Lua: luacheck. JavaScript and CSS: Biome. Workflows: actionlint and zizmor;
   - `make lint`, for everyone: hidden or bidirectional Unicode in any tracked text file is an error;
   - `make lint-code`: trailing spaces, the final newline and LF line endings in code and configuration files; codespell, with American spelling, on code and the guides; on pages, codespell's findings are warnings for the reviewer;
   - commits: the reformat on its own, then the type hints and the linters' fixes.
2. **Robustness and best practices, file by file,** in the threat model's order: first the code that reads contributors' input (lint, the filters, `build.py`, the authorship check, the workflows), then the rest. Each file is checked against current guidance for its language (Python 3.13, Lua 5.4 as Pandoc 3.1 runs it, current JavaScript and CSS, GNU make, GitHub's *Security hardening for GitHub Actions*). Every failure ends with a plain message and the right exit code, never a traceback, a hang or a half-written result. Each fix gets a test where one can be written; a finding that needs a decision goes to the maintainer.

   To check first, from the threat model (not yet confirmed):
   - TeX runs without a time limit, so a diagram that never finishes would hold CI until GitHub's six-hour limit;
   - regular expressions that read contributors' text could take very long on crafted input;
   - the pages declare no Content-Security-Policy. GitHub Pages can't send one as a header, but the template can carry it in a `<meta>` element, a second line of defense behind the HTML check;
   - malformed `references.bib`, `schemes.yml` and frontmatter, and very large pages, diagrams and files.

**Done when:** the maintainer has approved `SECURITY.md`; `make test` and `make lint-code` pass locally and in CI; `make lint-extra` passes locally, with the tools' versions and hashes recorded; every finding of part 2 is fixed or decided; and the reformat commit is in `.git-blame-ignore-revs`.

**Decided for step 10a** (approved 2026-12-16):
- **Before the trial:** step 10 is split. The audit (10a) comes before the maintainer acts as a contributor (10b), so the system is stable before contributors arrive.
- **The threat model is public; vulnerabilities are reported privately.** As Kerckhoffs's principle has it, a system must stay secure when everything about it but its keys is known. The repository is public, so every defense can be read in the code anyway; writing them down helps reviewers and future maintainers keep them. A weakness found and not yet fixed is reported privately and written down only once fixed.
- **Attacks and hardening open step 13,** once everything that can be done in theory is done: independent agents, guided by `SECURITY.md`, try to break the system before the launch is announced.
- **Code checks are for maintainers and CI, not contributors** (four groups, all in the Makefile):

  | Group | Tools | Where | Why |
  |---|---|---|---|
  | The toolchain (unchanged) | `DEBIAN_PACKAGES`, `DEBIAN_PACKAGES_GITHUB`, the font, the actions | Contributors and CI | Builds and checks the site |
  | `DEBIAN_PACKAGES_CODE` | black, flake8, mypy, bandit, lua-check, yamllint, codespell (about 92 MB, 63 small packages) | CI, maintainers | In Debian, so security fixes come with Debian, and they change only with the image. They check the code that reads contributors' input on every push. |
  | `make lint-extra` | Biome (JavaScript, CSS), actionlint (workflows; it runs shellcheck, from Debian), zizmor (workflow security) | The maintainer's computer: now, in each yearly window, and whenever `site.js`, `style.css` or a workflow changes | Not in Debian. In CI they would mean downloading programs on every run, a new supply-chain risk, to check files that rarely change. Pinned by version and SHA-256. |
  | Not used | ruff (not installable in Debian 13), Debian's eslint (version 6.4 of 2019, needs Node), markdownlint (needs Ruby), tidy (unmaintained), Stylelint and Prettier (need Node) | | |

  - *Why:* contributors install only what builds the site. Every change to code is still checked, in CI.
- **Python layout: black's default line length, 88,** with flake8 set to match. Lua, JavaScript and CSS use 88 as well.
- **Type hints, checked by `mypy --strict`.** *Why:* current Python practice, and it catches wrong arguments and unhandled `None` before they become bugs.
- **No new Markdown rules for contributors.** Pages keep one paragraph per line, with no width limit; the guides point to the usual references (Pandoc's manual, markdownguide.org) rather than adding rules to learn. *Why:* contributing should not start with learning a list of rules. Only hidden Unicode is an error in pages, since nobody can see it, so it can't be meant.
- **Settings live in the Makefile** as the tools' flags. Besides it, only two standard files: `.editorconfig`, which editors read, GitHub's browser editor included, and `.git-blame-ignore-revs`, which GitHub reads so that blame skips the reformat. *Why:* simple, portable and stable: one place for every setting, and nothing that depends on one tool's configuration format.
- **In each yearly window:**
  - groups 1 and 2: move `DEBIAN_IMAGE` to the current digest, and run `make test` and `make lint-code`. When a new Debian stable is out (every two years; next in 2027), move to it and fix what the newer linters flag, black's style changes included;
  - group 3: update each tool to its latest release, record its version and SHA-256, run `make lint-extra`, and fix its findings;
  - group 4: look again, as part of *Toolchain review*.

**How part 1 was done** (step 10a, 2026-12-16):
- **Settings chosen on GitHub** (*Advanced Security*): see *Repository settings*. CodeQL's default setup is an extra net for the code CI doesn't lint (`site.js`, the workflows); Copilot Autofix stays off.
- **Python:** black reformatted the 23 files on their own (`2662941`, in `.git-blame-ignore-revs`); the built site was byte-for-byte unchanged. Then every function got type hints, and all 25 files pass `mypy --strict`, flake8 at 88 and bandit. What the types brought into the open, now fixed:
  - `format_bib.py` handed out mixed tuples (`it[2]`, `*item[1:]`); it now returns `Text` and `BibEntry` records, and its four users read fields by name. An entry missing its closing brace or quote stopped with a traceback; it now says which entry isn't closed.
  - `lint.py` ran as one script at module level; it is now one function per file it checks, with the same rules and messages. Its old and new versions gave the same output and exit code on the repository and on all 20 lint test cases.
  - `add_scheme.py` crashed if `schemes.yml` lacked a list's heading; it now says so.
  - The test helpers' untyped dicts (the built site in `test_layout.py`, a page's names in `test_accessibility.py`, a section of the search index in `build.py`) are small dataclasses.
  - The color formulas in `test_colors.py` compute exactly what they did, checked on 300 random colors.
- **bandit:** the program calls use argument lists and no shell (B404, B603), the XML parsed is ePrint's, which Python's expat protects against the known XML attacks (B314, B405), and the tests use `assert` (B101): those are skipped in `BANDIT_FLAGS`, with the reasons. The four `urlopen` calls open only fixed https addresses or the http(s) links the link check keeps, each marked `# nosec B310` with why, so a new one is still flagged.
- **Lua:** luacheck finds nothing, at 88 columns. Two unused values are gone (`tikz.lua`, `maths.lua`). The filters' handlers are Pandoc's globals, so W131 is ignored. All diagrams rendered again from an empty cache gave the same site.
- **YAML:** yamllint passes. Long `uses:` lines, which hold a SHA and Dependabot's version comment, carry `# yamllint disable-line rule:line-length` above them.
- **The workflows** (actionlint, zizmor at its strictest): every checkout sets `persist-credentials: false`, since no later step needs the token in `.git`; the link job's `issues: write` moved from the workflow to the job; every permission says why; the link job runs one at a time; the jobs are named `Build`, `Authorship`, `External links` and `Deploy`, so the checks on a pull request read *Build* and *Authorship*, as the guide says.
- **JavaScript and CSS** (Biome): laid out at 88 columns; `isFinite` became `Number.isFinite`, string joins became template literals, an unused `catch` binding went. Compared with the old files, nothing else changed but whitespace, comments and trailing commas. `noDescendingSpecificity` is skipped (the reason is in the Makefile), and `"use strict"` stays, with a comment: `site.js` is a classic script, not a module, so that pages opened from disk still run it.
- **Text** (`site/tools/check_text.py`, `make test-text`): the new check found real invisible characters in its own first test file, written by the editor from `\u` escapes; the test now uses escapes only. `CITATION.cff` gained its final newline.
- **Spelling:** codespell, with American spelling, on code and guides: the British spellings left in this plan and in CONTRIBUTING.md are now American. On pages it reports, without failing, two typos for the content checks (in B-SIDH, "remains" misspelled; in a comment of a PIKE diagram, "nodes" misspelled) and twice the spelling of "analog" usual in mathematics, which is right.
- **For the session's own record:** to see how the check treats a tracked file, the session ran `git add -N` on its two new files and then `git reset` on them, changing the index, which the working rules reserve for the maintainer. Nothing was staged or committed; such tests now use a throwaway repository only.

**Decided at the end of part 1** (2026-12-16):
- **GitHub's Code Quality stays off.** It overlaps with `make lint-code`, whose tools we pin; its rules change when GitHub changes them; and it suggests AI-written fixes, against *Humans are responsible*. CodeQL's security scan stays on. Look again in the yearly *Toolchain review*.
- **The pages' spelling advice reaches the CI Summary:** `site/tools/spell_pages.py` prints each codespell finding in `index.md` and `schemes/` as a `warning:` line and never fails on it. "analogue", usual in mathematics, is an accepted word.
- **The typos codespell found** were fixed (B-SIDH "remains", a PIKE diagram comment "nodes"), as content commits of their own.
- **Actions settings** chosen with the maintainer: see *Repository settings*.

**Decided for part 2** (approved 2026-12-16; each limit may change when needed):
- **Time limits.** Every Pandoc run in `build.py` stops after `PAGE_TIME_LIMIT` seconds (60, in the Makefile), together with the programs it started (LaTeX, dvisvgm), and the build ends with a message naming the page. Every workflow job has `timeout-minutes`: Build 30, Authorship 10, External links 30, Deploy 10. *Why:* one place covers every hang (TeX, dvisvgm, Pandoc, the filters), also for `make build` on a reviewer's computer. Rejected: a limit per diagram in `tikz.lua` (Lua can't time a program, so it needs a helper; TeX only).
- **Size limits,** about 8 times today's largest: a page 100 KB, `references.bib` 500 KB, `schemes.yml` 100 KB, any file Git would commit 1 MB, a diagram's SVG 1 MB. A file over its limit gets that error and no other check, so it can't reach slow code.
- **Frontmatter:** only `title`, `subtitle` and `date`, one line each, the value plain or in one pair of quotes, with no YAML syntax. **Pandoc reads no YAML from pages** (chosen 2026-12-16, after a test): `build.py` reads the frontmatter with these rules, stops with lint's message if a page breaks them, and gives Pandoc the fields in a metadata file it writes; the page's body follows without it, and `READER` switches off `yaml_metadata_block`. `build.py` also checks the layout of `schemes.yml` before `schemes.lua` reads it. *Why:* Pandoc reads YAML blocks as full YAML, anchors and aliases included (a 12-line frontmatter kept Pandoc 3.1.11 busy past 30 s), and anywhere in a page, not only at the top (a block in the middle of a page set "Contributors: Fake Person" on the home page, where `build.py` passes no credits). Rejected: rules in lint for every block Pandoc would read as YAML, which would copy Pandoc's rule and be easy to get wrong.
- **Content-Security-Policy** in the template's `<meta>`, checked by `test_html.py`. The session checks pages opened from disk (`file://`) in Firefox and Edge; the maintainer checks again in step 10b.
- **Hidden characters** in commit messages and a pull request's title and description fail the authorship check, as they do in files.
- **A failed build's `docs/` is left as it is:** make stops, and CI doesn't publish it.
- **The CodeQL alert** (`py/clear-text-storage-sensitive-data`, `test_diagrams.py`): a false positive, since the value is a random marker written to a temporary folder on purpose. Renamed (`secret` → `canary`); CodeQL closed the alert on the next push (`5023727`).
- **Links that leave the wiki.** External links and content are discouraged. Every page, the home page included, and every `url` in `references.bib` may link only to eprint.iacr.org, HAL (hal.science), arXiv, doi.org, the wiki's own site and repository, and the exceptions listed in `site/external-links.txt`: each one link on one page, with its reason (for example an attack described only on a blog). Pages load nothing from other sites, with no exception. Today's other links become exceptions (the home page's 13 resources; SIDH's sike.org; B-SIDH's velusqrt.isogeny.org), and the 8 `link.springer.com` urls in `references.bib` become doi.org links, in a content commit of their own. *Why:* a link to a stable archive outlives the site it points to, and every other link is a choice a reviewer makes, in one place.

**How part 2 was done** (step 10a, 2026-12-16). Each suspicion was tested before it was fixed, and each fix has a test. The tests for the time limit, the slow patterns, the `git ls-files` names, the Summary's fences and the metadata file were also seen to fail on the old code or a control.
- **Time limits.** `build.py`'s `run_limited` runs every Pandoc call in a process group of its own, and stops the whole group at `PAGE_TIME_LIMIT`. Stopping Pandoc alone is not enough: LaTeX goes on, holding Pandoc's output open, and the build hangs; the test (`test_diagrams.py`, a diagram running `\loop\iftrue\repeat`) catches that, by looking for programs still at work in the test's folder. After stopping, the output is waited for 5 s at most. On native Windows (untested) `taskkill /T` stops the tree. (Removed in step 11b: native Windows isn't supported.)
- **Slow patterns, confirmed.** Lint took 0.08 s on the wiki, and 4 to 30 s on 85 KB of crafted text, for each of: citation keys (`[` then many `@`), comments never closed, heading attributes (a long run of spaces), diagram fences without `}`, a frontmatter value with a long run of spaces, `references.bib` keys running across braces (`@x{@x{…`); and 2 s at 85 KB, 11 s at 200 KB, for `wiki.clean`'s and `apply_case`'s HTML tags (many `<`). Each now runs in linear time: a plain loop, or a pattern whose parts can't match the same text. Lint's output on the wiki is unchanged (compared with `HEAD`'s lint), and so is every page's frontmatter. `test_lint.py`'s "slow" cases run each in under 3 s; the fixed code takes about 0.1 s.
- **Slow patterns, not reachable.** `tikz.lua`'s SVG check is slow only on malformed XML, and dvisvgm 3.4.4 parses raw SVG as XML: it refuses a `<` never closed and writes unclosed attributes as well-formed ones, so the check sees neither. `site/tests/diagrams/large.md` shows it within a time limit, and would catch a dvisvgm that changed. The 1 MB limit and the page's time limit bound the rest; the patterns are unchanged.
- **Frontmatter and YAML.** A 12-line frontmatter with aliases kept Pandoc busy past 30 s, and a YAML block in the middle of a page set "Contributors: Fake Person" on the home page: hence the decision that Pandoc reads no YAML from pages. `build.py` gives Pandoc the page's body on standard input, the frontmatter's lines turned to blank lines so that line numbers stay the page's, and the fields in a metadata file; Pandoc reads such a file with the page's reader, so HTML in a title still shows as text (`test_html.py`, with a control). The filters learn the page's name from `PAGE_SOURCE`. The built site was byte-for-byte unchanged.
- **Content-Security-Policy.** In the template; `test_html.py` checks every page carries it before any script, that its hash is the theme line's (and gives the new hash when the line changes), and that nothing loads from another site. Headless Edge, run from WSL, loaded all 28 pages over http and from disk: `site.js` ran and no policy message appeared, while a copy with scripts forbidden showed the block. The 404 page works only when served, as before. Firefox is the maintainer's check (step 10b).
- **Links that leave the wiki.** `site/external-links.txt`, read by `wiki.link_policy`: lint checks the file and `references.bib`'s urls, `check_links.py` the links in each built page's content (the template's own links excepted), and both report an exception no longer used. 19 exceptions: the home page's 17 resources, SIDH's sike.org, B-SIDH's velusqrt.isogeny.org. `references.bib`'s 8 link.springer.com urls are now `https://doi.org/` and the entry's DOI (a content commit of its own).
- **Size limits** are in `site/tools/wiki.py` (`MAX_PAGE`, `MAX_BIB`, `MAX_SCHEMES`, `MAX_FILE`) and `site/filters/tikz.lua` (`MAX_SVG`); `check_text.py` leaves a file over `MAX_FILE` to lint.
- **Plain messages instead of tracebacks:** a diagram cache that can't be created or written (`tikz.lua`); a corrupt `.github-profiles.json` (`build.py`); git failing (`github_profiles.py`, `check_authorship.py`), and `--text` without its values; GitHub's API failing (`github_authorship.py`, still a failure); answers from Crossref or ePrint that can't be read (`wiki.py`: reported as a network error, which `verify_bib --changed` treats as a warning); `add_scheme.py --year` or `--broken` not a year; a file name that isn't UTF-8 (`check_text.py`).
- **Other fixes:** lint reads `git ls-files -z`, so an unusual name (`poké.qmd`) is no longer quoted past the `.qmd` and emoji checks; `check_text.py` shows 10 problems per file, then how many more; `check_authorship.py` reads each commit with its own `git show`, so a message holding the old record separator (0x1E) can't break the parse; `github_authorship.py` fails a pull request with more commits or files than the API lists (250, 3,000); `check_links.py` reports a relative link that climbs out of the site; the Summary page's code fences are longer than any run of backticks in the log; `new_page.py` refuses a name it can't write as a title; the CodeQL alert's variable is `canary` (decision above).
- **Checked, nothing to change:** `maths.lua`, `links.lua`, `discs.lua`, `layout.lua`, `refs.lua`, `biblinks.lua` (linear, and they read only what Pandoc parsed); `site.js` (all text goes in as text, never as HTML); `style.css`; `check_external.py`, `spell_pages.py`; the Makefile; the tests.
- **Tools:** `make test`, `make lint-code` and `make lint-extra` (Biome 2.6.11, actionlint 1.7.12 with shellcheck, zizmor 1.33.1, each matching its `_SHA256`) pass.
- **For the session's own record:** to check the policy in Firefox, the session started Firefox on Windows, headless, with a profile in the Windows temporary folder; the screenshots failed, and the maintainer stopped it. A headless Firefox it started may still hold `C:\Users\…\AppData\Local\Temp\wiki-csp-check`, for the maintainer to end and delete. The working rules now keep agents inside Debian.

3. **Maintainability and portability of parts 1 and 2** (agreed 2026-12-16): everything they changed or added, against step 8's rules. CI on `5023727` passed with no silent warning of ours (`deploy-pages` prints a `punycode` deprecation of GitHub's own).
   - `site/external-links.txt` keeps its format, with a short header and short reasons.
   - Code explains itself: short names and messages, comments only for a reason the code can't show.
   - **How it was done:** comments and docstrings added in parts 1 and 2 shortened throughout, and the references to this plan removed from the code ("step 10a", "today's" without a date). `test_lint.py`'s plain-failure cases were Python in strings; they are functions now, run in the test's own process, so flake8 and mypy check them. Off Linux, the check for LaTeX left running and the test of a file name that isn't UTF-8 say they were not run, instead of passing or crashing. README.md lists `PAGE_TIME_LIMIT`; `site/README.md` lists `external-links.txt` and says how the build hands pages to Pandoc (environment variables, limits). Kept as it is: `run_limited` in `build.py` (a module of its own would add a file for three functions). The code and tests grew from 9,916 to 11,391 lines since part 1 (tests 3,896 → 4,747). `make test`, `make lint-code` and `make lint-extra` pass.

4. **Checks for what parts 2 and 3 found by hand** (agreed 2026-12-16; kept lean, no new tool): `check_text.py --code` requires each code file to open with a comment saying what it does, and no plan step in code; `make test` makes Python's missing-encoding warning an error (PEP 597), which found two tests reading their tools' output in the system encoding (now UTF-8 both ways); the rules no tool can check are in the permanent section *Writing code*. Rejected: vulture (another tool) and a generic stress test of lint (hundreds of runs to find what the specific cases find).
   - **Each tool used fully, none for a one-off job** (approved 2026-12-16): a complexity limit of 15, tests included (flake8's `--max-complexity`, luacheck's `--max-cyclomatic-complexity`), with the 8 Python and 3 Lua functions above it split; luacheck checks against Lua 5.4; mypy also reports unreachable code, redundant and always-true conditions, possibly undefined variables and `ignore` without its code; Biome's complexity rule, if the Makefile can turn it on; `gh`, used only to open the link job's issue, is replaced by a few lines of Python, and `DEBIAN_PACKAGES_GITHUB` goes. Kept as they are: bandit, black, codespell, yamllint (YAML needs a parser), actionlint, zizmor, shellcheck.
   - **How it was done:** 11 functions split (in Python `lint.check_page` and `check_bib`, `check_links.check`, `add_scheme.main`, and the tests' `test_accessibility` parser, `test_html` checker, `test_maths` and `test_diagrams` mains; in Lua `maths.lua`'s `rewrite`, `tikz.lua`'s `check_svg`, `schemes.lua`'s `build_lists`), with the same messages; the built site, diagrams drawn again from an empty cache, was byte-for-byte unchanged. The new mypy checks and Lua 5.4 found nothing. Biome reports its complexity rule from the command line only as advice, so `make lint-extra` fails on its report (seen to fail on a crafted function). `site/tools/github_issue.py` (about 50 lines) opens the link job's issue through GitHub's API; `test_external.py` checks it against a local server that stands in for the API.

**Status for the next session** (2026-12-17; update it as work goes on):
- **Step 10a is done:** parts 0 and 1 (`d9b4352`, `0762fc6`, `d2609ff`), part 2 (`5023727`), parts 3 and 4 (`8fbd61c`); CI green on each; ticked in *Progress*.
- **Step 10b is done** (2026-12-17). Everything before its last part is pushed (up to `33787cb`, 2026-12-17). Done:
  - CONTRIBUTING.md's *In the browser*, rewritten screen by screen with the maintainer from a fresh fork: *One-time setup*, *Make a change*, *Check your preview*, *If something goes wrong*, *Open a pull request*, *Review and merge*, *Before your next change*. No horizontal arrows are left in it.
  - Trial card steps 1 to 8: the deploy test, the failing build, the authorship test, and pull request #1 (the home-page text), reviewed locally, squash-merged and live.
  - Every message our tools write says where, Error and Fix, parts A and B (*Messages say Error and Fix*, below); the run's Summary page and annotations (`site/tools/github_summary.py`).
  - Recorded below: *Found in the trial, and decided* (options, not requirements; no arrows; organized by task; review is local, previews the contributor's own; no claim of accessibility, the subtitle stays).
- **Last part of 10b, done in its session (2026-12-17):** the maintainer decided that the browser is for small changes, and that `TODO` is a marker, not all or nothing (*Found in the trial, and decided*). CONTRIBUTING.md: the local setup is the main route, *Make a change* became *Fix something or add a Progress entry*, and §6.1 and §6.6 say where `TODO` may stand. Lint and its tests follow (`check_sections` in `site/tools/lint.py`, `site/tests/test_lint.py`). No browser recipe for a new page is written.
- **Closing 10b (approved 2026-12-17):** README.md's fifth principle asks readers to try NVDA, JAWS, VoiceOver and the manual checklist and report; step 11 is split into 11a (the local route, written in a fresh local trial) and 11b (the rest of the documentation), and step 12 is gone; the favicon stays a task for later. *Edit this page* was checked from the maintainer's second account, `t-padma`, with no fork and no write access (*Review is local*, below); step 1 of *Fix something or add a Progress entry* now says that **Fork this repository** makes the fork and opens the editor. 10b is ticked. The account now has a fork, which step 11a can use.
- **Step 11a, parts 1 to 3 done** (2026-12-17, not yet committed): decisions approved and recorded (*Decided for step 11a*); README.md's *Install* and CONTRIBUTING.md's *On your computer* written in place of §3 to §5, and corrected step by step in the trial (*Trial log (step 11a)*); `add_scheme.py`'s usage text and the Makefile's header use placeholders. The trial went from a clean `wiki-test` to pull request #2, its first-time approval, a local review, a second push and approval, and the close, unmerged. **Next:** the maintainer reviews the changes, removes `wiki-test`, judges whether *Done when* holds, commits, pushes and ticks 11a; then step 11b.
- **Step 11b, written** (2026-12-17, not yet committed; *How step 11b was done*). **Next:** the maintainer reviews it, commits (STYLE.md and `site/tests/test_docs.py` are new: `git add` them), pushes and ticks 11b; then step 13.
- **Step 11b, where it stands** (2026-12-17, for the next session): Debian 13, Fedora 45, openSUSE Tumbleweed and Arch pass `make test`; native Windows isn't supported (the build refuses). Still to do in 11b, agreed with the maintainer: (1) ~~**Ubuntu in WSL**~~ (done 2026-12-17: 24.04 and 26.04 pass with the Debian line; `MIN_PANDOC` lowered to 3.1.3, 24.04's; *Trial log (step 11b, other systems)*). The minimums are the oldest versions tested, not proven floors: the code would run on Python 3.10 (its type hints need it), but nothing older than 3.12 has been tested. (2) ~~**macOS once on GitHub's runners**~~ (done 2026-12-17, in three runs: both routes pass, BasicTeX with `LIBGS`, and Homebrew's `texlive` with `dvisvgm`. The first run led to fixes A and B, and A to further sandbox fixes; *Trial log (step 11b, other systems)*). The branch `macos-trial`, its worktree and the Ubuntu trial distributions are removed, and README.md's *Install* gives every system that passed. The maintainer confirmed the sandbox and dvisvgm fixes and marks 11b done (2026-12-18); they commit and push it, which closes holes on `main` as pushed. **Then step 12** (a container for local work): the tool is decided (Podman, Docker also working; the desktop app on Windows and macOS; `make` targets only; `make review` refuses without a container). It starts by checking those tools' current releases, then settles step 12's open questions. The layers added in 11b stay, as inner layers.
  - *Ubuntu steps (done; what was run differs slightly, see the trial log):* `wsl --install -d Ubuntu-26.04 --name wiki-ubuntu26` and `wsl --install -d Ubuntu-24.04 --name wiki-ubuntu24`; in each: `cd ~`, README.md's two Debian lines (`sudo apt update`, `sudo apt install git make pandoc python3 texlive-latex-base texlive-latex-recommended texlive-pictures texlive-fonts-recommended dvisvgm`), the version line (`pandoc --version | head -1; python3 --version; dvilualatex --version | head -1; dvisvgm --version; make --version | head -1; git --version`), `git clone https://github.com/isogeny-crypto/isogeny-crypto.github.io.git && cd isogeny-crypto.github.io`, then `make -k test 2>&1 | grep -E "^FAIL|^note|tests? failed|all .* passed|make: \*\*\*|Error:"`. On 24.04, if the build says Pandoc is too old: `make -k MIN_PANDOC=<its version> test` with the same filter; paste both. Afterwards `wsl --unregister` each.
  - *macOS plan (done; it ran on a push, not by hand, see the trial log):* a workflow file on a throwaway branch of the maintainer's fork only, run by hand (`workflow_dispatch`), on `macos-latest`: Homebrew installs `pandoc`, `python`, `git`, `make` and TeX Live (the `texlive` formula, or the BasicTeX cask plus `tlmgr install` for the files in `TEX_FILES`), then `make test` with the run's output on its page. Never merged into the wiki; the branch is deleted afterwards. Look at Homebrew's current TeX Live options first, and expect the sandbox's paths to meet macOS's `/var` to `/private/var` link.
- **For step 11b, from the 11a trial** (done in 11b): *Reviewing a PR*: **Approve workflows to run** after each push of a newcomer's, the review screens, *Comment* or *Request changes*, *Allow edits by maintainers*; CONTRIBUTING.md §6 to §8 still say `npm` and `.qmd`, and §6.1 "create a draft"; `new_page.py` points to STYLE.md, "Page structure", which 11b writes; other systems' package managers (Ubuntu 24.04's Pandoc may be too old: to check). For step 13: GitHub's warning that one merged change lifts a contributor's approval, for SECURITY.md.
- **For the session's own record** (step 11a): while reading the Makefile, the session ran `wsl.exe --version`, a Windows program, which the working rules forbid. It only printed WSL's version (3.0.5) and changed nothing.
- **Not done in 10b:**
  - Asked of readers, in README.md's fifth principle: NVDA, VoiceOver, JAWS and the rest of the *Accessibility checklist (manual)*.
  - Left for step 11a, with the maintainer's second account: the wait for a first-time contributor's checks, and a review from a second account.
  - Not done: opening the page from disk.
- **Later, a task of its own:** a favicon, so browsers stop getting a 404 for `/favicon.ico`.

*Trial log (step 10b):*
- Done: *One-time setup* (rewritten, all six steps); *Make a change* steps 1 to 4 (step 3 rewritten: the button and the branch name `YOUR-USERNAME-patch-1`); the deploy test of trial card step 1 (*If something goes wrong* quotes GitHub's message); the home-page change, in three commits on `gkorpal-patch-1` (the text is in the trial card); the failing build of trial card step 4.
- The failing build showed that a newcomer could neither find the message nor act on it, so every message is being rewritten (*Messages say Error and Fix*, below). Part A of that was written and pushed, `make test` and `make lint-code` passing.
- Part A pushed, and the failing build run again on a new branch, `gkorpal-patch-2` (run 49797253280): the maintainer found *What to fix* and could act on it ("it's clear"). Corrected from what the run's page showed: annotations come below the Summary, not at the top, and their title says only Error or Warning, as GitHub shows the file and line itself.
- Pull request #1, from `gkorpal-patch-1`, opened with *Contribute*, then *Open pull request* (*Open a pull request* steps 1 and 2 rewritten: two yellow boxes offer *Compare & pull request*, one per branch, so the guide uses *Contribute*; GitHub's suggested title, from the branch's name, is to be replaced). *Build* and *Authorship* passed; *Authorship* reads a pull request from a fork (step 7's open question: yes, run 49799589004). Trial card step 6: "Generated with a tool" added to the description, *Authorship* failed with its message (run 49800412612). Found: the Fix named the wrong buttons (corrected: the description's Edit is under ..., the title has a pencil), and reaching the message took ..., then *View details*.
- Trial card step 7 done (2026-12-17): the maintainer reviewed pull request #1 locally (*Reviewing a PR*, step 6), commented, added the commit on the same branch, and squash-merged it; *Build*, *Deploy* and *Authorship* passed on `main` (run 49805708897) and the live site shows the new home page. Branch deleted, fork synced (*Sync fork*, then *Update branch*), `git pull` done. Found: the fork's one preview shows the branch built last (so review became local, *Review is local*, above).
- Browser checks (2026-12-17, the maintainer): in Firefox, the console shows no Content-Security-Policy message; its one error is a 404 for `/favicon.ico`, which the site doesn't have (browsers ask for it): to fix later, a small task of its own. Narrator with Edge struggled with line breaks and didn't read the maths, or much else, well, so README.md's fifth principle says so (*No claim of accessibility*, below). Edge's console: checked by the maintainer (2026-12-17). Not done: the page from disk. NVDA, VoiceOver, JAWS and the rest of the *Accessibility checklist (manual)* are asked of readers instead (README.md, fifth principle).
- Part B of the messages written and pushed (2026-12-17, up to `4ba357b`); `make test lint-code` passes. The checks of the built site (HTML, accessibility, layout) name each page's source and say whether its text or the build causes the problem (`wiki.BUILD_FIX`); the maintainer tools (`add-scheme`, whose notes are now warnings, `new-page`, `verify-bib`, `check-external`, whose issue lists each link as a message, and the GitHub tools) and `schemes.lua`'s warnings say what to do; and each test suite prints a failed case as a message on its own file, quoting the checked tool's output indented (`wiki.test_failure`, `wiki.quoted`), so the Summary reads it as one message. Untouched: other programs' output, and argparse's own usage errors.
- The two recipes left, *Add a Progress entry* and *Write a new page*, were not written (2026-12-17): the maintainer, having made a change in the browser, found a whole page too much there, and a *Progress* entry the same steps as a fix (*The browser is for small changes*). Asked what lint's `TODO` rules were for, they found the all-or-nothing rule overreaching (*TODO is a marker, not all or nothing*).

**10b. Browser trial** (maintainer)

*Why:* the browser is the newcomers' main route. It must work before the docs describe it.

The session writes a step list for the browser route. The maintainer follows it in their own fork:
- the one-time fork setup,
- editing a page,
- opening the preview link,
- opening a PR,
- triggering the authorship check,
- a review round.

Problems found are fixed in the same step.

The maintainer also checks the Content-Security-Policy (step 10a) in Firefox and in Edge or Chrome, on Windows: Edge was checked headless from WSL in step 10a, Firefox not.
1. In WSL, run `make preview`; in each browser, open `http://localhost:8000/` and the SIDH page, press F12 and choose *Console*, then reload the page.
2. The page is styled, the maths is set in its font, the dark-mode button shows next to the title and switches the theme, and typing `sidh` in the search box lists results.
3. The console shows no message naming "Content-Security-Policy" or "Content Security Policy".
4. Open the SIDH page from disk as well: in the browser's address bar, `file://wsl.localhost/Debian/home/<you>/isogeny-crypto.github.io/docs/schemes/key-establishment/sidh.html`. Steps 2 and 3 hold, except search, which no browser allows from disk.

If a step fails, note the message: the policy is in `site/template.html`.

The maintainer also runs the *Accessibility checklist (manual)* below. For screen readers and maths, record which read the MathML formulas as maths (NVDA, JAWS if available, VoiceOver, Narrator) in this step's results: the *Accessible* principle in README.md claims no screen-reader support until then (step 9).

**Done when:** the maintainer has completed the route with no help beyond the step list.

**Decided for step 10b** (approved 2026-12-16):
- **The step list is the guide itself:** CONTRIBUTING.md's new section *In the browser*, after *1. Ways to contribute*, unnumbered until step 11 renumbers the guide. The trial tests the text contributors will read; step 11 proofreads it and makes the guides coherent.
  - *Why:* a separate list would be written twice.
- **What gets in the way is fixed now,** not left for step 11, which keeps the remaining documentation, proofreading and a coherence audit:
  - the PR template: *Change*, *Source*, *Preview link* and four checkboxes, with no hidden comments, since a squash merge makes the description the commit message;
  - **claims are gone:** `work-on-page.yml` is deleted; CONTRIBUTING.md's *Ways to contribute* says to open an issue first for a page or a *Progress* section; *Reviewing a PR* no longer mentions claims; the maintainer deletes the `claimed` label now (step 13 no longer does);
  - *Propose a scheme* asks "Who adds it?": "I'll add it myself, in a pull request" or "Please add it for me", and names `make add-scheme`.
- **Discs name their techniques:** `torsion`, `quaternion` and `group-action` replace `r`, `b` and `g`, which came from the old red, blue and green; the field stays `disc:`, as in `disc: torsion=50 quaternion=50`.
  - `TECHNIQUES` in `site/filters/discs.lua` is the one list: lint and `make add-scheme` take the keys from it (`technique_keys()` in `site/tools/wiki.py`), and the home page's legend is drawn from it (`[]{.disc-legend}`).
  - Adding a technique is a row there, a pattern, a color class in `style.css` and a checkbox in *Propose a scheme*. `make test-colors` checks all four, the form included. The palette has two colors left, `brown` and `purple`; a sixth technique would need a new palette.
- **The maintainer trials alone** (option a), with a fresh fork (the old one was deleted). Not tested, and so recorded: the wait for a maintainer's approval before a first-time contributor's checks run; *Edit this page* as someone without write access, who GitHub sends to their fork; a review from a second account. A colleague's trial, when one is available, covers them. (*Edit this page* without write access was checked on 2026-12-17 with the maintainer's second account; the other two are left for step 11a.)
- **Found while writing the guide:** someone with write access to the org's repository, as maintainers have, would change the wiki itself through *Edit this page*. The guide tells them to open the file in their fork instead.
- **The trial's pull request is real:** the home-page changes from step 11's brief, approved 2026-12-16, and merged, so the trial covers the merge and the live deploy too.
- **If the authorship check can't read a pull request from a fork** (the open question of step 7), it is fixed in this step: `github_authorship.py` fetches the pull request from GitHub's API by its number, with a test.
- **One branch, `main`** (above, *How each step is worked*). The lead maintainer pushes to it directly while they are the only maintainer; from the second maintainer on, every change goes through a pull request (*Maintainers*).
- **Search** (asked about 2026-12-16): two small bugs in `site/js/site.js` are fixed. The index is downloaded once, however fast someone types; only the latest search's results are shown; and if the index can't be loaded, the box says "Search is unavailable" instead of doing nothing, and the next search tries again. How search works is now in README.md (*How a build works*), and its limits in *Known issues*.
- **The toolchain is reviewed each December** (the new permanent section *Toolchain review*), recorded after the maintainer asked whether Typst, Nix or other tools should replace TeX, TikZ and Pandoc.

**Decided for step 10b, in its session** (approved 2026-12-16). The session works in three parts: (1) before the trial, it fixes what was noticed at the end of 10a; (2) the maintainer trials, and the session fixes each point reported; (3) it records the results.
- **Known problems are fixed before the trial** (option a), so the trial tests the corrected text. Rejected: trialling first, which spends trial time on known problems and needs a second trial of the fixes.
  - *One-time setup:* the first build, on `main`, comes before *Deployment branches → No restriction*. GitHub's own rule lets `main` deploy, so the first build works either way, and the setting is explained once a change on a branch is the next thing to do. (The old order worked too: step 7 found that GitHub creates `github-pages` as soon as the Pages source is "GitHub Actions"; the 10a note had missed that.)
  - The guide says where the preview's address is shown (*Settings → Pages*, and the run's *Deploy* box), explains *branch*, *workflow*, `patch-1` and *Comparing changes* where they first appear, and says what to do when no build starts or *Deploy* fails. GitHub's message for a branch that may not deploy is quoted as the trial shows it.
- **The workflow explains a failed deployment** (option b): a step in the *Deploy* job, run only when publishing fails, writes to the run's Summary which setup steps to check. A few lines of YAML, no permission and no tool. It can't explain a branch that may not deploy: GitHub stops that job before any of its steps runs, and shows its own message on the run's page; the guide covers it. Rejected: the guide alone; a Python check of the fork's Pages settings through GitHub's API (60–100 lines and a test, a further permission, and not known to be able to read the environment's rules).
- **The trial provokes a branch that may not deploy, once,** to record GitHub's message for the guide (trial card, step 1).
- **Fixes to CONTRIBUTING.md during the trial wait until the trial's pull request is merged,** which changes CONTRIBUTING.md too, so the two don't conflict.

**Found in the trial, and decided** (2026-12-16):
- **Options, not requirements.** The guides suggest ways of working, each with what it gives and what it costs, and contributors choose. Only what is necessary is enforced, by the three merge blockers: *Build*, *Authorship*, and a maintainer's approval. In the pull request form, *Change* and *Source* are asked for (the *Preview link* field was dropped later, when review became local). Its boxes are reminders, which nothing checks: the preview (if there is one), responsibility for every statement, and diagrams' `fig-alt`; the box for the fork's build is dropped, since the pull request's own *Build* check shows it. *Why:* the aim is that knowledgeable people can share what they know with as little friction as possible.
- **The trial card was mistaken for the guide.** Its step 1 changed a setting that exists only after setup steps 4 and 5, and didn't say so; *One-time setup* itself was clear. *Why it matters:* a trial must test the guide, so the card says only what to test beyond it, after the guide step it follows.
- **No horizontal arrows in what contributors read** (CONTRIBUTING.md, the `.github` templates, CI and tool messages): a click path is written in words, such as "click **Settings**, then **Pages** in the list on the left". *Why:* the arrow can't be typed, and only readers of software manuals know it means "then". The external-link marker ↗ on the site stays. The *No emoji* decision's "arrows such as → are kept" now holds for maintainers' files only.
- ***In the browser* is organized by task** (approved; changed 2026-12-17, *The browser is for small changes*, below: one recipe, *Fix something or add a Progress entry*, and no browser recipe for a new page): *One-time setup*, then one recipe each for *Fix something on a page*, *Add a Progress entry* and *Write a new page*, start to finish; *Check your preview* and *Open a pull request* are written once and linked from each recipe. *Why:* contributors know the field and should only have to follow their own task; every task matters, from a one-line fix to a page.
- **Previews are optional** (changed during the trial, 2026-12-16; at first: for every task). *One-time setup* says what it gives (the contributor's own preview) and what doing without it means, and that it can be skipped: *Edit this page* makes the fork, and the pull request's *Build* check still builds the change. *Why:* seeing the change helps contributors trust it, but six setup steps shouldn't stand in the way of a one-line fix.
- **No claim of accessibility** (the maintainer, 2026-12-17, after the screen-reader trial). README.md's fifth principle, now *Friendly to every reader*, says we try to make the wiki easy to read for everyone, lists the steps taken, says what isn't there yet (screen readers and the maths), and asks for suggestions, which we work in. *Why:* claim no more than has been checked. The subtitle, "A collaborative, accessible reference ..." (`index.md`, `CITATION.cff`, the repository's About), stays: being collaborative and accessible is the wiki's core goal, which it may state before reaching it (the maintainer, 2026-12-17).
- **Review is local; previews are the contributor's own** (approved 2026-12-16, in the trial). Maintainers have the local setup and build each pull request on their computer to review it (*Reviewing a PR*, step 6); the pull request form no longer asks for a preview link, and keeps the box "I checked my change on my preview (if I have one)" as a reminder for contributors. *Why:* a fork has one preview site, showing the branch built last, so a link in a pull request is not a stable view of it; a local build always shows exactly the pull request. Previews stay for contributors working online, who see their maths and diagrams there. Rejected: previews per branch, each at its own address (code and a permission for a view only the contributor needs now); dropping previews.
  - Seen on 2026-12-17, with the maintainer's second account (no write access, no fork): *Edit this page* shows "You need to fork this repository to propose changes." and a button **Fork this repository**, which makes the fork and opens the editor at once, with no *Create fork* page. The editor's banner says the change goes to a new branch in the fork, and **Commit changes...** opens *Propose changes* with no choice of branch. **Propose changes** made the branch `patch-1` in the fork, not `YOUR-USERNAME-patch-1` as for the maintainer's own fork, and opened *Comparing changes* on the wiki's repository. The guide's step 1 says so, and steps 3 and 4 name the branch `patch-1`. **Create pull request** there opened the form with the commit message, `boo`, as the suggested title (the maintainer's branch, with three commits, got its name, *Gkorpal patch 1*), the template filled in, and a first-time tip on the right; *Open a pull request* step 2 now says both. The form was closed without submitting; the branch `patch-1` stays in `t-padma`'s fork until the maintainer deletes it.
- **Steps say what to do, not what the page looks like:** what to click, with where it is only in a word or two, such as "(top right)". A page is described only when the reader must check something on it before going on. *Why:* enough to finish the task, nothing that distracts from it (corrected in the trial: a draft that explained the layout was too much).
- **The guide is written screen by screen with the maintainer:** from a fresh fork, the maintainer sends a screenshot of each page, and the session writes that step from it. *Why:* the session can't open GitHub, and descriptions must match what GitHub shows.
- **Messages say Error and Fix** (approved 2026-12-16, after the failing build of trial card step 4: the maintainer found lint's message only by unfolding *Full output*, and couldn't tell from "remove the <!-- comment -->: pages are built without raw HTML" what to do). *Why:* contributors meet these messages more than any other text, and maintainers read them too.
  - **The form:** three lines, where (a file, or `file:line`), `Error:` what causes the failure, `Fix:` how to make it go away (the maintainer's choice, over one line); `Warning:` for advice. One function writes them (`wiki.message`), and the tests read every message back (`wiki.read_messages`) to check the form. MAINTAINING.md, *Writing code*, has the rule.
  - **Where contributors see them:** both ways the maintainer chose. The run's Summary page leads with the failed check in plain words, then *What to fix*, then *Warnings*, then the full output, folded; and each problem is a GitHub annotation, at the end of the run's page and on its line in a pull request (as seen in the trial: annotations come below the Summary) (`site/tools/github_summary.py`, in place of the Summary step's shell script). Found while writing it: the log quotes contributors' text, so GitHub's workflow commands are off while the checks run (a token random for each run); the annotations escape their text. Both are tested (`test_workflows.py`) and in SECURITY.md.
  - **Every message, in two parts, each a commit.** Part A, what contributors meet: lint and the helpers it shares (`wiki.py`, the bibliography entries' lines), the text check, the build and the diagram filter, the authorship check and its GitHub layer, the link check of the built site, and the warnings of the spelling advice and `verify_bib`. Part B: the other checks of the built site (HTML, accessibility, layout, maths, colors), the maintainer tools (`add-scheme`, `new-page`, the bibliography tools, the external-link check, the GitHub tools), `schemes.lua`'s warnings, and the test suites' own output when a code test fails. Other programs' output (LaTeX, Pandoc, flake8 and the like) is quoted after our message, not rewritten.
- **The browser is for small changes** (the maintainer, 2026-12-17, after the trial). *In the browser* keeps one recipe, *Fix something or add a Progress entry*, reached through *Edit this page* (or *Report an issue*, to report instead). A new page or a whole section is written on one's own computer, and there is no browser recipe for it. *One-time setup* stays, optional, with its pros and cons: a preview online with nothing installed, at about 3 minutes a change. The guides focus on the local setup; contributors may use any system, and only Debian is tested. *Why:* in the trial, each preview took minutes and review wasn't possible online, so a whole page written that way is impractical. Online is for readers who spot something and fix or report it, and a fix credits them. Rejected: separate browser recipes for *Add a Progress entry* (the same steps as a fix) and *Write a new page*.
- **TODO is a marker, not all or nothing** (the maintainer, 2026-12-17). A `TODO` paragraph tells readers more is to come, and may stand beside written paragraphs in any section, *Progress* included, so one entry can be added while its `TODO: ePrint …` reminders stay. Lint keeps: no empty section (write it, or write `TODO`); the Overview written, with at least one paragraph not starting with `TODO`, citing the scheme's paper there; in *Progress*, every paragraph a bullet or `TODO`. Dropped: a section that starts with `TODO` may hold only `TODO` paragraphs. *Why:* the build does nothing with `TODO`, and the rule enforced a written or unwritten state that nothing used, while it stopped contributors adding one entry or part of a section. Whether a section is good enough is the reviewer's call, which lint can't make.

*Trial card.* Follow CONTRIBUTING.md's *In the browser* word for word, on `main` as pushed. Note every point where it was unclear or wrong, and how long each part took.

1. *One-time setup*, from a fresh fork. (Done 2026-12-16: with GitHub's default `main` rule, a branch's *Deploy* failed although the fork's owner is its administrator, so setup step 6 is needed; the message, under *Annotations* on the run's page, is quoted in *If something goes wrong*. With *Selected branches and tags* and no rule at all, every branch deployed.) Then, once: in **Settings → Environments → github-pages**, set *Deployment branches and tags* back to **Selected branches and tags** with `main` only, make any change on a new branch, and copy *Deploy*'s message from the run's page; delete that branch and set **No restriction** again.
2. *Make a change*, in your fork (you have write access), on a new branch: in `index.md`,
   - the opening paragraph becomes:
     > Welcome to the **Isogeny-based Cryptography Wiki**. This site serves as a repository of knowledge detailing post-quantum cryptographic schemes built on the hardness of finding isogenies between elliptic curves.

     (The maintainer's wording, 2026-12-16, in place of a draft that read too unlike their style.)
   - under `## Getting Started` (the heading stays), its three paragraphs become the approved wording in step 11's brief (*Approved wording for Getting Started*);
   - the legend becomes:
     > **Legend:** each disc shows a scheme's share of each technique: []{.disc-legend}. A name without a link has no page yet; a year range such as (2011–2022) gives the year a scheme was published and the year it was broken.
   - in *Contributing*, the first paragraph stays and the two bullets become (approved 2026-12-16, in the trial: the guide is linked for every kind of change, not only for writing a page):
     > - **Spotted an error?** Use the *Report an issue* link on any page, or fix it yourself with *Edit this page*. Both links are in the right-hand column, or at the end of the page on a narrow screen.
     > - **Want to write up a scheme?** Any scheme listed above without a link is waiting for a page. It helps to open an issue first saying which one you plan to write, so no one else starts the same page.
     >
     > The [contributing guide](https://github.com/isogeny-crypto/isogeny-crypto.github.io/blob/main/CONTRIBUTING.md) walks through every kind of change step by step, from a one-line fix to a new page, in the browser or on your own computer.

     The link is a full address: CONTRIBUTING.md isn't part of the built site, so a relative link would be broken there.
3. (Done in one commit with step 2 in the trial; the second commit is step 4.)
4. A second commit on the same branch, and a failing build, once (*Make a change*, step 4): from your branch, add a line `<!-- trial -->` to `index.md`. The build must fail, and its Summary must say why in words you understand. Remove the line.
5. *Check your preview*, in light and dark mode, and on a phone. Check search there by hand, as *Known issues* lists (search, Enter, Escape, offline).
6. *Open a pull request*. Then edit its description to add a line "Generated with a tool": *Authorship* must fail. Remove the line: it must pass again.
7. *Review and merge*: review the pull request locally, as *Reviewing a PR* step 6 says; comment on it as a reviewer would, make the change on the same branch, and check that the pull request updates. Then **Squash and merge**, check the live site within a few minutes, delete the branch, and *Sync fork*.
8. On your computer: `git switch main && git pull`.

Record here: the links of the runs (the fork's build, the pull request's *Build* and *Authorship*, the failed and passed *Authorship*, the deploy from `main`), whether *Authorship* read the fork's pull request, and the points to fix. Then run the *Accessibility checklist (manual)*, and fill in:

| Screen reader | Browser | Reads formulas as maths? | Notes |
|---|---|---|---|
| NVDA | Firefox | | |
| Narrator | Edge | No | Struggled with line breaks, and read the maths, and much else, poorly (2026-12-17). |
| VoiceOver | Safari | | |
| JAWS (if available) | | | |

**11a. Local route, written in a fresh local trial** (maintainer, with the session)

*Why:* the local setup is the main route (*Two routes, the local one the main one*): contributors write pages there, and maintainers review there. It is written as the maintainer follows it, as *In the browser* was in step 10b, so it describes what works. (Decided 2026-12-17, after 10b: at first, step 11 wrote all the documentation and step 12 trialled the local route, but there was no local guide yet to trial. Step 12 is gone; step 11 is split into 11a and 11b.)

The maintainer follows the route on a clean throwaway Debian: for example `wsl --install -d Debian --name wiki-test`, where WSL supports `--name`. Fallback: a clean `debian:13` container. They run each step and paste what it printed; the session writes the step from it. Steps say what to do, not what the screen shows. The session writes:
- README.md's requirements and install: Debian commands, with official download links for other systems.
- CONTRIBUTING.md's local route: setup, workflow and adding a scheme page (now §3 to §5), with `make` in place of npm and no `draft:`.

The trial uses the maintainer's second GitHub account, without write access: fork, clone, a change, a pull request. It also covers what 10b couldn't: the wait before a first-time contributor's checks run, and a review from a second account (the lead maintainer reviews, as in *Reviewing a PR*). The pull request is closed without merging (*No new content until launch*), unless the maintainer decides otherwise.

**Done when:** the maintainer has completed the local route on the clean machine with no help beyond the docs.

**Decided for step 11a** (approved 2026-12-17). The session works in three parts, as in 10b: (1) it drafts the guide from the Makefile and the tools, and writes the trial card; (2) the maintainer follows the draft word for word, pasting what each step printed, and the session corrects each step from it; (3) it records the results.
- **The trial machine** is a second WSL distribution, `wiki-test` (`wsl --install -d Debian --name wiki-test`), removed afterwards with `wsl --unregister wiki-test`. Fallback: a clean `debian:13` container. *Why:* WSL with Debian is the guide's own route for Windows. All WSL2 distributions share one network, so a second `make preview` at the same time needs `make PORT=8001 preview`.
- **A fresh fork:** `t-padma`'s fork from 10b, with its `patch-1` branch, is deleted, and the trial forks again. *Why:* the guide's first step is tested, from a clean start.
- **Any Git setup; SSH walked through** (corrected 2026-12-17, in the trial: at first the maintainer was to sign in with the GitHub CLI). Contributors whose Git already pushes to GitHub keep their setup. For those new to Git, an optional step walks through an SSH key (`ssh-keygen`, the key added on GitHub, `ssh -T git@github.com`), and one sentence links GitHub's guide for the other ways. The tested route is plain `git` over SSH; nothing depends on the GitHub CLI. *Why:* SSH needs no program beyond Git's own, and works with any host; contributors with their own setups shouldn't have to change them.
- **Headings:** the local route is one unnumbered section, *On your computer*, in place of §3 to §5, with *One-time setup*, *Make a change*, *Adding a scheme* and *Before your next change*. *Adding a scheme* keeps the name in `DOCS` (`site/tools/wiki.py`), so lint's messages don't change. *Open a pull request* and *Review and merge* stay written once, in *In the browser*, and both routes use them. Step 11b renumbers the guide.
- **Least interaction with the website:** after the fork, the work is done in the terminal. The fork is brought up to date with an `upstream` remote (`git pull upstream main`, then `git push origin main`), not with **Sync fork**. The pull request is opened in GitHub's form, from the link `git push` prints. *Why:* the local route should need the website only for the fork and the pull request. The form shows the template's fields and boxes, and is written once for both routes.
- **The trial's change:** `make new-page` for SQISign, which is listed without a page, with a short Overview; and `make add-scheme` with `--dry-run` for the guide's example (ePrint 2026/1014, "Updatable FESTA"), which writes nothing. The pull request is real, from `t-padma`, but it is a test, not a contribution: the maintainer closes it without merging.
- **Other systems' package managers** (winget, Homebrew, dnf, zypper, pacman), with the names checked and dated, are written in step 11b: they can't be tried here. 11a writes the Debian route (WSL and ChromeOS included) and the official download links.

*Trial card (step 11a).* Follow README.md's *Install* and CONTRIBUTING.md's *On your computer* word for word, on `main` as pushed, signed in to GitHub as `t-padma`. After each numbered step of the guide, paste what the terminal printed (or describe what the page showed), and note where the text was unclear or wrong and how long the step took.

1. Before you start: delete `t-padma`'s fork from 10b (in the fork, click **Settings**, then **Delete this repository** at the bottom). On Windows, in PowerShell: `wsl --install -d Debian --name wiki-test`, then open it and create its user. In it, `cat /etc/debian_version` should print 13 or a 13.x number.
2. README.md's *Install*.
3. *One-time setup*, all of it, the SSH key included.
4. *Adding a scheme*: run step 2's `make add-scheme` command with `--dry-run` added (it writes nothing), then step 3 for SQISign, which is listed already: `make new-page ARGS='SQISign'`. Write a short Overview citing the paper.
5. *Make a change*, steps 2 to 5, and *Open a pull request*. The checks should wait for a maintainer's approval (a first-time contributor). Note what `t-padma` sees.
6. As the lead maintainer, `gkorpal`, on the main machine: approve the run, then follow *Reviewing a PR* step 6, and leave a review comment asking for a small change.
7. As `t-padma`, on `wiki-test`: make the change on the same branch, commit and push, as *Make a change* says, and reply to the comment. Check that the pull request updates and its checks run again, this time without waiting for approval. (They did wait: GitHub's rule holds until a first merge; see the log.)
8. As `gkorpal`: close the pull request without merging, with a comment saying it was a test.
9. As `t-padma`: *Before your next change*. Then delete the branch, and remove the machine: `wsl --unregister wiki-test` in PowerShell.

Record here: the links of the runs, how long the first-time approval took to appear and where, and the points to fix.

*Trial log (step 11a):*
- Card step 1 (2026-12-17): `t-padma`'s old fork deleted; `wiki-test` made; `/etc/debian_version` is 13.5.
- Card step 2: README.md's *Install* lines ran and the packages installed. Nothing reported unclear. The download size and the time it took weren't recorded.
- Card step 3, *One-time setup* steps 2 and 3: the Git name (the GitHub username) and email (the noreply address) set. Fixed, at the maintainer's request: step 2 says both are public, in the wiki's history, that the name may be the GitHub username, and where the noreply address is, to keep one's own private; `ssh -V` shows OpenSSH 10.0p2, so Git's install brought SSH; `ssh-keygen`, the key added on GitHub, and `ssh -T git@github.com` worked as written. The server's fingerprint matched GitHub's published ED25519 one. Fixed: step 3.1 labels the key with the email used to log in to GitHub, as GitHub's guide does, and says the label only names the key (OpenSSH's sshd(8): the comment "is not used for anything"); it needn't match step 2's public email. The session first, wrongly, asked for the two to match. Step 3.4 says a passphrase is asked for there too, and quotes GitHub's greeting.
- Card step 3, *One-time setup* steps 4 to 6: fork, clone and `make preview` worked as written; the preview opened in the browser. Nothing reported unclear. The output and the first build's time weren't recorded.
- Card step 3, the Emails page (screenshot): the noreply address is in the text at the top ("All web-based Git operations will be linked to …"), not under *Keep my email addresses private* as the session had written from memory; step 2 fixed.
- Card step 4: *Make a change* step 1's four lines worked (`git push origin main` asked for the key's passphrase). The guide's `make add-scheme` example failed: "Updatable FESTA" is already in `schemes.yml` (line 50), so the running example is stale. `make new-page ARGS='SQISign'` created `schemes/digital-signature/sqisign.md`; its message points to STYLE.md, "Page structure", which step 11b writes. `make lint` before writing gave the two expected errors (the subtitle, the Overview), each clear; `make preview` built 28 pages in 4.7 s.
- Decided (the maintainer, 2026-12-17): `make add-scheme`'s example uses placeholders (`YYYY/NNNN "NAME" --list LIST --disc "DISC"`), each explained, in *Adding a scheme* step 2, `add_scheme.py`'s usage text and the Makefile's header; `make new-page` keeps Updatable FESTA, which is listed without a page. *Why:* a real unlisted scheme goes stale as soon as someone lists it, as this one had. Asked, and answered from the code: `add-scheme` inserts the `references.bib` entry in year order and appends the `schemes.yml` line at the end of its list; the home page sorts each list by year either way (`schemes.lua`), so step 2 now says so.
- Card step 4, the page: with the subtitle and an Overview written, `make lint` passed (0 errors, 0 warnings) and `make preview` built 28 pages in 4.6 s; the preview served the SQISign page.
- Card step 5, *Make a change* steps 3 to 5: `make test` passed (its authorship check saw 0 commits, as it ran before the commit; CI checks them); `git status`, `git add`, `git commit` and `git push -u origin add-sqisign` worked as written, the push asking for the passphrase and printing the link the guide quotes (`…/pull/new/add-sqisign`, after `remote:`). Fixed: step 3 says `make test` prints a line for each check, that its last line is *make test passed.*, and that it stops at the first check that fails.
- Card step 5, *Open a pull request* (screenshot): the link `git push` printed opened the wiki's own *Open a pull request* form (`isogeny-crypto/…/compare/main...t-padma:isogeny-crypto.github.io:add-sqisign`), with base `isogeny-crypto/isogeny-crypto.github.io`, `main`, head `t-padma`'s fork, *Able to merge*, the commit message as the title, and the template filled in. The first-time box ("It looks like this is your first time opening a pull request in this project!", with links to the contributing guidelines, the code of conduct and the security policy) covered the end of the row, where the branch shows. Fixed: step 1 says to close it.
- Card step 5, the pull request: #2 (`https://github.com/isogeny-crypto/isogeny-crypto.github.io/pull/2`), "t-padma wants to merge 1 commit into isogeny-crypto:main", the description as written, *Allow edits by maintainers* left ticked (GitHub's default; the guide doesn't mention it: for step 11b, *Review and merge*). Its *Checks* tab shows 0: nothing ran yet, as for a first-time contributor. GitHub also offered *Try the new pull requests Overview page!* (*Try Overview*, *Not now*), a passing GitHub feature the guide leaves out.
- Card step 5, the first-time wait (screenshots, about a minute after opening): `t-padma` saw no checks at all, only *Merge status* with a red mark, *This branch has not been deployed* ("No deployments") and *No conflicts with base branch*; nothing said the checks were waiting for a maintainer. Fixed: *Open a pull request* step 4 says what a first pull request shows, and that the deployment box is normal. Card step 6: `gkorpal` approved the run (the approval's button and wording weren't captured: for *Reviewing a PR*, step 11b); the pull request then showed *Some checks haven't completed yet*, *2 queued checks*: *Authorship / Authorship (pull_request)* and *Build / Build (pull_request)*, each "Queued — Waiting to run this check...". It also showed *Copilot cannot watch this pull request* (a GitHub feature, left out of the guide) and, to `gkorpal`, **Squash and merge**, not clicked.
- Card step 6, the checks (screenshots, about 7 minutes after opening): *All checks have passed*, "1 skipped, 2 successful checks": *Authorship* in 19 s, *Build* in 2 min, *Build / Deploy (pull_request)* skipped. The approval's wording wasn't recorded the first time; it was at the second push (below). `t-padma`, on GitHub's new Overview page, saw *Merge is blocked: User does not have push access to the repository.* Fixed: *Open a pull request* step 4 says the skipped *Deploy* and *Merge is blocked* are normal. To `gkorpal`, **Squash and merge** was enabled: no ruleset protects `main` until step 13.
- Card step 6, the review: `gkorpal` built #2 locally with *Reviewing a PR* step 6 (the commands worked as written; the page looked right), then, on **Files changed**: the **+** beside line 9, the comment "too short", **Start a review**; then **Submit review** (top right), which opens *Finish your review* (a comment box; *Comment*, "Submit general feedback without explicit approval.", *Approve*, and further choices below), with "fix it", **Submit review**. The pull request shows *gkorpal left a comment*: the review was sent as *Comment*, not *Request changes*. For step 11b's *Reviewing a PR*: these screens, and the approval of a first-time contributor's run.
- *Request changes* (asked by the maintainer, 2026-12-17): it is the third choice in *Finish your review*, below *Approve*, seen only by scrolling the box. Without a ruleset it only labels the review; once `main` requires an approval (step 13), GitHub's *About protected branches* says that if an admin requests changes, "that person must approve the pull request before the pull request can be merged". The maintainer: either way, a pull request needs a maintainer's approval to be merged. For step 11b's *Reviewing a PR*: when to use *Comment* and when *Request changes*.
- Card step 7 (screenshots): `t-padma` changed the Overview, committed *Expand the SQISign Overview* and pushed with plain `git push`; the pull request showed the new commit at once. Replied "done" to the comment and resolved it ("t-padma marked this conversation as resolved."). Found: the checks waited for approval again, *Some checks need approval*, "This workflow requires approval from a maintainer.", *Checks: 2 workflow approvals pending*. GitHub's first-time rule holds until a contributor has a pull request merged, so every push waits, not only the first (the trial card had expected otherwise). Fixed: *Open a pull request* step 4 and *Make a change* step 6 say so. For step 11b's *Reviewing a PR*: a newcomer's checks need the maintainer's approval after each push. Confirmed by GitHub's *Managing GitHub Actions settings for a repository*: "Only users who have never had a commit or pull request merged into this repository will require approval to run workflows." Its warning, that one harmless merged change (a typo fix) lifts the approval for that person from then on, is for step 13's attack and hardening, and SECURITY.md.
- Card step 7, the second approval (screenshots, `gkorpal`): in the merge box, *2 workflows awaiting approval*, "This workflow requires approval from a maintainer." (with *Learn more about approving workflows.*), and on its right a button, **Approve workflows to run**. One click, no dialog; then *Some checks haven't completed yet*, *2 queued checks*. For step 11b's *Reviewing a PR*: this box and button, after each push of a newcomer's.
- Card step 7, the second round's checks: *All checks have passed*, *Authorship* in 22 s, *Build* in 2 min (about 3 min in all), *Deploy* skipped.
- Card step 8: `gkorpal` closed #2 unmerged, with the comment "Closing: this was a test of the local route, not a contribution. Thank you" (**Close pull request** beside **Comment**); GitHub shows *Closed with unmerged commits*.
- Card step 9: *Before your next change*'s three lines worked as written (`Deleted branch add-sqisign (was 018fbe4).`; the push asked for the passphrase and printed `- [deleted] add-sqisign`). Left to the maintainer: `wsl --unregister wiki-test`.
- Help beyond the docs: the session quoted each step's commands from the guide, adding only the trial card's own (the dry run, SQISign, `ssh -V`); every gap found was fixed in the guide as it came up.

**11b. Documentation**

*Why:* this was the original request, newcomer-friendly guides. They are written after the trials so they describe what actually works.

1. Write everything under **Documentation** above that 11a didn't.
   - The headings named in `DOCS` in `site/tools/wiki.py` must exist, as written there: lint's messages point to them (step 5). Add a test that checks each one, and the *Principles* headings of README.md and CONTRIBUTING.md (step 9).
2. Rewrite MAINTAINING.md's permanent sections: *Reviewing a PR*, *Common tasks*, *Known issues*, *Citation metadata*, *Repository settings*. Add a checklist for the yearly upgrade window.
3. ~~Update the `.github` templates~~ (done in step 10b): check them for coherence with the rewritten guides.
4. Update `CITATION.cff`.
5. Check every outside link is live.

**Done when:** all of it is written, the links are checked, and the maintainer has reviewed it.

**Decided for step 11b** (approved 2026-12-17):
- **STYLE.md** holds the content rules: *Page structure*, *Writing*, *Math and diagrams*, *Links and citations*, *Progress*, *Page checklist* (from CONTRIBUTING.md §6.1 to §6.4, §6.6 and §8, brought up to date). `site/tests/test_docs.py` (`make test-docs`, in `make test`) checks that every `FILE.md, "Heading"` named in the code, the workflows and the templates exists, and the *Principles* headings of README.md and CONTRIBUTING.md.
- **Other systems: one line per package manager, with Repology** (option a). README.md's *Requirements* links each tool's [Repology](https://repology.org) page, which gives its package name and version on each system; a table names each package manager, the systems it serves (apt: Debian, Ubuntu, ChromeOS, WSL; dnf: Fedora; zypper: openSUSE; pacman: Arch; winget: Windows; brew: macOS) and its own package search. (Changed 2026-12-17, at the end of 11b: the install lines first written for each manager were dropped, the maintainer doubting they would work. Their names had been looked up in each manager's archive, but a name existing didn't show that the packages chosen hold `tikz-cd` and `amssymb`, or that the commands end up on the PATH; untested lines invite copying one that fails. Changed again later in 11b: each system's line came back once tried, *Other systems, tried in WSL and on Windows*, below.) Repology doesn't cover winget: Windows readers get `winget search` and Microsoft's own list, github.com/microsoft/winget-pkgs (official only). *Why:* package names and versions stay current at their source, and readers can check that a version is new enough.
- **Other systems, tried in WSL and on Windows** (the maintainer, 2026-12-17, after the install lines were dropped; it changes *Reference platform*, where maintainers tested only Debian):
  - **Requirements say what is needed, not only package names:** the programs and the TeX files the build uses (`article.cls`, `amsmath.sty`, `amssymb.sty`, `tikz.sty`, `tikz-cd.sty`, `pgfsys-dvisvgm.def`, and `latex` and `dvisvgm`), and how to find which package holds a file on each system. *Why:* package names differ between systems; what a package holds doesn't, so readers can work out their own.
  - **Each system's install line is given for the version it was tried on** (such as Fedora 45), and maintainers try them again in each yearly window (*Upgrades*). (Refined at the end of 11b, the maintainer finding *Requirements* repetitive: *Install* lists only the systems tried, each with its line, and one paragraph for the rest, with the search by file and Repology; the tables of package managers and their searches, and the per-tool Repology links, are gone.) *Why:* robustness: the wiki shouldn't depend on one distribution. CI still runs only Debian, the reference platform.
  - **A system that fails is worked on until it passes,** as part of that robustness. A fix in the code, if one is needed, is proposed to the maintainer first.
  - **Native Windows:** if it fails in our code, the failure is recorded and README.md says that native Windows may be tried at one's own risk, WSL being the route that works; a fix is a task of its own.
  - **TeX Live on Windows:** README.md says what TeX Live must hold; readers install all of it, or only what is needed.
  - Order: Fedora 45, openSUSE Tumbleweed, Arch Linux (each a throwaway WSL distribution), then winget on Windows.
- **CONTRIBUTING.md: unnumbered headings, the local route first:** *Principles*, *Ways to contribute*, *Before you start*, *On your computer*, *In the browser*, *Pull requests and review*, *Authorship and AI*, *Getting help*, *Scope*, *Bibliography*, *Home-page lists*, *Home-page links*, *Don't edit*. *Why:* names survive reordering, and the main route comes first.
- **Reviews:** *Request changes* when something must be fixed before merging (a wrong statement, a missing source), *Comment* for suggestions. Contributors untick *Allow edits by maintainers*, and maintainers don't push to a contributor's branch. Requested changes are written as plain comments, never as GitHub's suggested changes, and contributors make a suggested change themselves rather than click **Commit suggestion**. *Why:* the contributor is the change's one author (*Authorship and AI*); GitHub makes the author of an applied suggestion a co-author, which fails *Authorship*.
- **`CITATION.cff`:** the author is the entity "Isogeny-based Cryptography Wiki contributors"; `type: dataset`; `date-released` stays 2026-06-01, the repository's first commit.
- **The monthly link job also checks the guides and templates** (option b): README.md, CONTRIBUTING.md, STYLE.md, MAINTAINING.md, SECURITY.md, CODE_OF_CONDUCT.md, `site/README.md`, and the `.github` issue forms and pull request template, each dead link with its file and line, in the same issue; tested. The page link policy doesn't apply to them. *Why:* guides link to outside documentation, which moves.

**How step 11b was done** (2026-12-17, not yet committed):
- **STYLE.md** written from CONTRIBUTING.md §6.1 to §6.4, §6.6 and §8, brought up to date: MathML, not MathJax; links to `/schemes/…/x.md`; the diagram block, its packages and the palette as `tikz.lua` has them (`blue`, `teal`, `brown`, `purple`, `magenta`, tints to 20); a borrowed assumption whose scheme has no page gets `TODO` (there are no drafts); `make` commands; the outside references of *Documentation* (Pandoc's manual, markdownguide.org, learnlatex.org, Detexify, CodeCogs, tikz.dev, quiver, Mathcha).
- **CONTRIBUTING.md** in the approved order, unnumbered. The two routes keep the trials' text; *Open a pull request*, *Review and merge* and *Commits* form *Pull requests and review*; new: *Before you start* (GitHub's glossary and *Introduction to GitHub*), *Authorship and AI*, *Getting help*; *Bibliography*, *Home-page lists* and *Home-page links* with `make` and `.md`; *Don't edit* names today's generated files and `site/`. Contributors untick *Allow edits by maintainers* and don't click **Commit suggestion**.
- **README.md:** *Requirements* links each tool's Repology page; *Install* has the table of package managers and their package searches, with no install lines (decision above). The install lines first written were looked up on 2026-12-17, should a later session test them in WSL's Fedora, openSUSE Tumbleweed and Arch distributions: Fedora `pandoc python3 texlive-collection-latex texlive-collection-latexrecommended texlive-collection-pictures texlive-collection-fontsrecommended texlive-dvisvgm`; openSUSE `pandoc-cli python313` and the same TeX Live names; Arch `pandoc-cli python texlive-basic texlive-latex texlive-latexrecommended texlive-pictures texlive-fontsrecommended texlive-binextra`; Homebrew `pandoc python@3.13` and the casks `mactex-no-gui` or `basictex`; winget `JohnMacFarlane.Pandoc Python.Python.3.13 Git.Git GnuWin32.Make`, and no TeX Live package. Known doubts: whether the TeX collections hold `tikz-cd` and `amssymb`, `python3` on macOS, `make` and `python3` on Windows' PATH.
- **MAINTAINING.md:** *Reviewing a PR*, *Common tasks*, *Citation metadata* rewritten; *Repository settings* and *Known issues* corrected (the first-time approval; local builds credit git names); new *Upgrades*, the yearly window's checklist, which `dependabot.yml` already named.
- **Home page, *Contributing*** (wording approved by the maintainer, 2026-12-17): the second bullet says pages are written on your own computer; the last paragraph says the browser is for a one-line fix, and links STYLE.md.
- **Other files:** `CITATION.cff` (the entity author, `type: dataset`); *Propose a scheme* (`#scope`, *Home-page lists* by name); `config.yml` (a link to STYLE.md); `schemes.yml`'s header comment and `tikz.lua`'s message name sections, not numbers; the Makefile (`test-docs`, STYLE.md in `CODESPELL_FILES`).
- **Checks:** `site/tests/test_docs.py` found, before the rewrite, `dependabot.yml`'s missing "Upgrades" and three old anchors in MAINTAINING.md; it passes now, and each of its five controls fails as it should. The link job (`check_external.py`) reads the guides too (`guide_links`), each link with its file and line; its test has two new cases, seen to fail first. `make check-external`, 2026-12-17: 139 links, 1 dead (STYLE.md on GitHub, live once pushed), 5 refused or timed out for an automated visit, all opened by the maintainer in a browser (2026-12-17): github.com/signup, repology.org's Python page and packages.ubuntu.com open (the last very slowly, and without its styles); the BIRS workshop and the 2011 ePrint archive page open behind Cloudflare's check. None is dead.
- **For the session's own record:** a retry of those five with a browser's User-Agent was refused by the session's permissions, rightly: the sites refuse automated visits on purpose. The maintainer checks them by hand.

*Trial log (step 11b, other systems):*
- Fedora 45 (WSL, dnf5 5.4.6.0), `dnf provides "*/FILE"`: `article.cls` and `latex` in `texlive-latex`; `amsmath.sty` in `texlive-amsmath`; `amssymb.sty` in `texlive-amsfonts`; `tikz.sty` and `pgfsys-dvisvgm.def` in `texlive-pgf`; `tikz-cd.sty` in `texlive-tikz-cd`; `dvisvgm` in `texlive-dvisvgm`; `pandoc` in `pandoc-cli` (3.7.0.2), not `pandoc`; `python3` in `python3` (3.15.0); `make` in `make` (4.4.1); `git` in `git-core` (2.56.1). The by-file method works as written.
- Fedora 45, the smallest set from those answers (`git-core make pandoc-cli python3 texlive-latex texlive-amsmath texlive-amsfonts texlive-pgf texlive-tikz-cd texlive-dvisvgm`: 280 packages with their dependencies, 341 MiB to download, 913 MiB installed, about a minute): Pandoc 3.7.0.2, Python 3.15.0, pdfTeX of TeX Live 2026, dvisvgm 3.6, make 4.4.1, git 2.56.1. `make test` ran up to `test-diagrams`, where 24 cases failed: dvisvgm "PostScript header file tex.pro not found" (and `texps.pro`, `special.pro`, `color.pro`), then "undefined in TeXDict". Found: TikZ's dvisvgm driver writes PostScript specials, which dvisvgm reads with dvips's header files; Debian's `texlive-base` holds them, so the Debian route never showed the need. The list of what TeX Live must hold names them.
- Fedora 45, with `texlive-dvips` (one package, 2 MiB; `dnf provides` also lists `color.pro` in `a2ps`, an unrelated program, so a file search can find a same-named file outside TeX): 22 of the 24 diagram cases pass. The two that read a file outside the diagram's folder (`files.md`, with `\openin` and with `\input`) fail: the diagram built instead of being rejected, with no `openin_any = p` message, and was cached. The canary check found no leak. Under investigation (a sandbox setting, `SECURITY.md`): whether TeX Live 2026 refuses the file silently, and so the protection holds while the rejection doesn't.
- The sandbox, measured outside the wiki (a secret file, then `\input` of its absolute path): on Debian 13 (pdfTeX 1.40.26, kpathsea 6.4.0, LaTeX 2024-11-01), `-cnf-line=openin_any=p` refuses it ("not found", exit 1), and refuses a main file given as `../in.tex`. On Fedora 45 (pdfTeX 1.40.29, kpathsea 6.4.2, TeX Live 2026), with the same setting, the file **is read** (exit 0, the secret in the DVI), and `../in.tex` is accepted: the setting seems to have no effect there. The wiki's canary check missed the leak, because dvisvgm draws text as glyph outlines (`--no-fonts`), so a leaked secret is never text in the SVG; only the check that the diagram must be rejected caught it. Debian 13, where CI runs, is not affected. Next: whether the setting works when given as an environment variable.
- **Cause, from TeX Live 2026's own `texmf.cnf`** (Fedora 45, lines 701 to 715): "as of 2026, openin_any no longer has any effect; the underlying kpse_in_name_ok and related functions always return true. [...] there were obscure ways to inject arbitrary input from the supposedly-forbidden areas, so it gave a false sense of security. Since it apparently has no practical use, seems best to simply declare it a no-op." (thread: https://tug.org/pipermail/tex-live/2025-December/051965.html). Passing it as an environment variable changes nothing (`kpsewhich` reports `p`; the file is read). So the diagram sandbox's read protection, which SECURITY.md relies on, is gone from TeX Live 2026, and by TeX Live's own account was weaker than claimed before. Debian 13 (TeX Live 2024) and so CI are unchanged today; Debian 14 (2027) will very likely ship TeX Live 2026 or later. Decision needed (asked 2026-12-17).
- **Decided (the maintainer, 2026-12-17): diagrams move to LuaTeX, with a sandbox of our own, now, in this step.** "We don't push issues for future. We face them head on." `dvilualatex` (which writes DVI for dvisvgm, as `latex` does) runs with `--safer` and an init file of ours that lets a diagram read only its own folder and TeX Live's installed files, through LuaTeX's file callbacks, and wraps Lua's own file functions, since a diagram can run Lua (`\directlua`). Test first: attack cases for every way of reading known (`\input`, `\openin`, `\read`, `../` and absolute paths, pdfTeX's file primitives, `\directlua` with `io.open`, `io.lines`, `dofile`, `/proc/self/environ`, a link out of the folder), each checked for a leak in the log, the DVI and the SVG, not only as text; then all diagrams rebuilt and their output diffed. Rejected: staying on pdfTeX (no restriction left from TeX Live 2026; it also reads files with `\pdffiledump` and the like); scanning the source (TeX builds command names at run time); ConTeXt (it has a sandbox, but isn't LaTeX: no `amsmath`). **bubblewrap**, an operating-system sandbox around LaTeX, is noted as a possible further layer (*Toolchain review*), not now: likely refused inside GitHub's container without loosening it, Linux only.
- Fedora 45, after the move to LuaTeX (pushed as `96af67d`): `git pull`, `make clean`, `make test`: **passed**, every attack case included, with TeX Live 2026, where `openin_any` no longer works. `dvilualatex` needed nothing beyond the packages already installed (`texlive-latex` pulls in `texlive-luatex`). README.md's *Install* gives the line that worked: the smallest set found by file, plus `texlive-dvips`.
- openSUSE Tumbleweed 20261102 (WSL, zypper 1.14.102), `zypper search --provides "tex(FILE)"` and `"/usr/bin/PROGRAM"`: `texlive-latex` (`article.cls`), `texlive-amsmath`, `texlive-amsfonts` (`amssymb.sty`), `texlive-pgf` (`tikz.sty`, `pgfsys-dvisvgm.def`), `texlive-tikz-cd`, `texlive-cm` (`cmr10.tfm`); `texlive-latex-bin-bin` (`dvilualatex`), `texlive-dvisvgm-bin`, `pandoc-cli`. Not answered: `tex.pro` (openSUSE's packages don't publish dvips's headers as `tex(…)` names; on Fedora they are in `texlive-dvips`, which openSUSE has too); `python3` is provided by every Python (Tumbleweed's current one is `python313`); for `make` and `git` zypper matched part of the path and listed unrelated packages. Also found: openSUSE's `sudo` asks for root's password, and the terminal opened in the Windows home folder (`/mnt/c/Users/…`), so `cd ~` first.
- openSUSE Tumbleweed, installed with `git make pandoc-cli python313 texlive-latex texlive-latex-bin texlive-amsmath texlive-amsfonts texlive-pgf texlive-tikz-cd texlive-cm texlive-dvisvgm texlive-dvips`: Pandoc 3.14, Python 3.13.18, LuaTeX 1.24.0 (TeX Live 2026), dvisvgm 3.6, make 4.4.1, git 2.56.1; `kpsewhich` found dvips's four headers. `make test` first failed only on Pandoc 3.14's deprecation of `--mathml` (every math test, then the build and the checks of the built site); the diagram tests, sandbox included, passed. After the fix (`4007e32`), `make -k test`: everything passed, with no notes. README.md's *Install* gives the line.
- Arch Linux (WSL image, root), after `pacman -Syu` and `pacman -Fy`, `pacman -F FILE`: `texlive-latex` (`article.cls`, `amsmath.sty`), `texlive-pictures` (`tikz.sty`, `tikz-cd.sty`, `pgfsys-dvisvgm.def`), `texlive-basic` (`amssymb.sty`, `cmr10.tfm`, the four dvips headers), `texlive-bin` (`dvilualatex`), `dvisvgm` (a package of its own), `pandoc-cli`, `python`, `make`, `git`. The first match for `amssymb.sty` was `r-simpleitk` and for `color.pro` `a2ps`: same-named files outside TeX, so the search is read for TeX's package. Installed `git make pandoc-cli python texlive-basic texlive-latex texlive-pictures texlive-bin dvisvgm` (333 packages, 1.19 GB): Pandoc 3.11, Python 3.14.10, LuaTeX 1.24.0 (TeX Live 2026), dvisvgm 3.7, make 4.4.1, Git 2.56.1. `make -k test`: lint, authorship, math, colors, external links and HTML passed; every diagram case failed, `good.md` included, and so did the build. Cause: "LaTeX Error: File `xcolor.sty' not found" (TikZ loads it, and so does the preamble's palette); on Fedora and openSUSE `texlive-pgf` brings it as a dependency, on Arch it is in `texlive-latexrecommended`. With that package added: **everything passed** (the maintainer, 2026-12-17); `wiki-arch` removed. Found: README.md's list of what TeX Live must hold had missed `xcolor.sty`, and the message blamed the diagram ("at line 1 of the diagram", "correct the diagram's TeX") for a gap in the installation.
- **Decided (the maintainer, 2026-12-17): the TeX files the diagrams need are one list in the code** (`TEX_FILES` in `site/build.py`), grouped by what each is for. The build checks them with `kpsewhich` before anything else and names any that is missing; README.md's *Requirements* lists the same files, and `test_docs.py` checks the two agree. In a diagram, a missing package file (`.sty`, `.cls`, `.def`, `.fd`, `.tfm`, `.pro`) is reported as an installation problem pointing to README.md, while a missing TikZ library stays the diagram's error. *Why:* "this exposes a weakness of our code": the dependencies were written down in a guide nothing checked.
- **How it was done:** `TEX_FILES` and `missing_tex_files` in `site/build.py` (one `kpsewhich` run for all twelve files; `kpsewhich` is a fourth TeX Live tool in `TOOLS`, `KPSEWHICH` in the Makefile and README.md's variables); `check_tools` adds the problem once the tools run, and its LaTeX check moved to `latex_problems` (complexity 17 to under 15). Seen to work: with a `kpsewhich` that hides `xcolor.sty`, the build stops before any page with "TeX Live lacks xcolor.sty, which the diagrams need." `tikz.lua`'s `missing_package`, tested by `site/tests/diagrams/install.md` (a missing `.sty`, and a missing TikZ library, which stays the diagram's error); `test_diagrams.py` checks `missing_tex_files` with two stand-in `kpsewhich`; `test_docs.py` checks README.md's *Requirements* against `TEX_FILES`, with a control. README.md: the files grouped by purpose, and Arch's entry. `make test` and `make lint-code` pass on Debian 13.
- **Decided (the maintainer, 2026-12-17), after asking what someone sees when they build with a tool missing:** each missing tool already gets "Error: X was not found (looked for 'COMMAND')" and a link; two gaps closed. **A Python too old** (3.9 and earlier, as on Debian 11) crashed on the type hints before the build's own version check: `wiki.py` now checks `MIN_PYTHON` right after its imports, before its first type hint, and every script imports `wiki` (or `build`) before defining anything (`check_external.py`'s imports moved to the top for this); `test_text.py` checks both rules with Python's parser, with a control for each. **`dvilualatex` without its format** would have failed on the first diagram: the up-front check also asks `kpsewhich -engine=luatex dvilualatex.fmt` (`has_format`), tested with the stand-ins. Not ours to catch: no `make` or no `python3` at all, where the system's own message names the missing program (README.md, *Requirements*).
- **Native Windows** (the maintainer's PC, 2026-12-17): Git 2.56.1, Python 3.12.10 (`py`), TeX Live 2024 (LuaTeX 1.18.0, dvisvgm 3.2.2, kpathsea 6.4.0) were there; Pandoc 3.14 (`JohnMacFarlane.Pandoc`) and make 4.4.1 (`ezwinports.make`) came from winget. `make -k PYTHON=py test`: lint, authorship, math, colors, links, layout, HTML and accessibility passed, so the site built, diagrams included. Failed: **the sandbox**: "reads a file with input" built, was cached, and so read the file outside, since `tikz-sandbox.lua` splits `$TEXMF` on `:` (Windows uses `;`, and every path has `C:`) and treats any path not starting with `/` as inside the diagram's folder; the canary check missed the leak (text drawn as outlines). Also, tests assuming Unix: a file name that isn't UTF-8 (NTFS took it, Git refused it, and the helper ended in a traceback), `/proc/self/environ`, a path climbing to `/`, and a refused connection, which times out on Windows.
- **Decided (the maintainer, 2026-12-17): native Windows isn't supported.** The build refuses to run there (`check_tools`: "native Windows isn't supported: the diagram sandbox needs a Unix system …"; fix: WSL), and the sandbox refuses as a second line; `make lint` still works. `run_limited`'s Windows branch (`taskkill`) is removed. README.md, SECURITY.md (*Not covered*), and this file's *Known issues* and *Reference platform* say so. Rejected: teaching the sandbox Windows paths (drive letters, backslashes, `;`, case, network and short names, folder links: easy to get wrong, and nothing tests Windows regularly); a warning alone.
- **Decided with it: the leak test sees a drawn secret.** The canary's file now holds `\errmessage{LEAKED-<canary>}`, so a diagram that reads and uses it stops with the canary in TeX's error, which `tikz.lua` quotes; each control now requires the canary in LaTeX's output, which proves the file is read, not only that LaTeX ran. The `loadfile` and `lfs.dir` cases have no such control: they touch the file without putting its text in LaTeX's output. All diagram tests pass on Debian 13.
- **Ubuntu, both trials** (2026-12-17) tested `b483a89` with the uncommitted changes above (the refusal on Windows, the Python guard, the drawn canary). They were copied in with `wsl.exe -d Debian -- git -C /home/gkorpal/isogeny-crypto.github.io diff | git apply`. `wsl.exe` warned "Failed to translate '\\wsl.localhost\…'" (the current folder) but still ran the command, and the new tests ran.
  - Setup in each: `wsl --install -d Ubuntu-XX.04 --name wiki-ubuntu-XX04` (`--name` worked), then a user name and password. The terminal opens in `/mnt/c/Users/…`, so `cd ~` first. Debian's `apt` line works unchanged.
  - **Ubuntu 26.04.1 LTS:** 152 packages and 3 upgrades, 242 MB to download, 862 MB installed. Pandoc 3.7.0.2, Python 3.14.4, LuaTeX 1.22.0 (TeX Live 2025), dvisvgm 3.6, make 4.4.1, Git 2.53.0. `make -k test`: **everything passed**; the build took 8.6 s for 27 pages. On first start Ubuntu asks, once per Windows account, whether to send Canonical system reports (`[Y/n/e]`).
  - **Ubuntu 24.04.5 LTS:** 134 packages and 2 upgrades, 227 MB to download, 769 MB installed. Pandoc 3.1.3, Python 3.12.3, LuaTeX 1.17.0 (TeX Live 2023), dvisvgm 3.2.1, make 4.3, Git 2.43.0.
    - `make -k test`: every step that needs no Pandoc passed. `test-diagrams`, `test-maths` and the build each stopped with "Error: Pandoc 3.1.3 is too old: the wiki needs Pandoc 3.1.11 or later." and "Fix: install a newer Pandoc (https://pandoc.org/installing.html)."; the checks of the built site then found no site.
    - `make -k MIN_PANDOC=3.1.3 test`: **everything passed**. That includes every diagram case and every math case and fix, and the control showing that Pandoc 3.1.3, like 3.1.11, makes plain brackets stretch without the filter. It also includes the math option probe (`--mathml`), and the build (9.8 s). So 3.1.11 wasn't the floor.
    - This was also the first trial of Python 3.12 itself (`MIN_PYTHON`), of TeX Live 2023 and of make 4.3.
  - Found in 24.04's first run: with no built site, `check_links.py` prints its error and then "check_links: 0 pages, 1 broken internal link(s).", counting its own error as a broken link. Harmless, since the run fails either way, but the count misleads. Fixed (the maintainer asked, 2026-12-17): with no built site, `check_links.py` prints its one message and stops; `test_links.py` checks it, and fails on the old code.
  - Both distributions were removed afterwards.
- **Done, as agreed before the trial** (lower the minimum only if everything passes): `MIN_PANDOC` is 3.1.3, in the Makefile and README.md's *Requirements* and *Variables*. README.md's *Install* has an Ubuntu bullet under *Debian*, beside WSL and Chromebooks (the maintainer kept the heading): 24.04 or later, the same `apt` line, both versions tried. Ubuntu 22.04 (Pandoc 2.9, Python 3.10) stays too old.
- **Decided (the maintainer, 2026-12-17): each minimum is the oldest version tested,** none lower. Lowering one takes a trial on a system with the older version. Applied:
  - `MIN_TEXLIVE` from 2022 (never tried) to 2023, Ubuntu 24.04's.
  - Git from "any" to 2.43, Ubuntu 24.04's.
  - make first from 3.81 (read from make's manual, never tried) to 4.3, Ubuntu 24.04's; then back to 3.81 once macOS's own make passed (second macOS run, below).
  - Pandoc 3.1.3 and Python 3.12 were tried already.
- **macOS, the trial's setup** (2026-12-17): a workflow written by the session, on the branch `macos-trial` of `gkorpal/isogeny-crypto.github.io`, testing the same changes as the Ubuntu trials. It differs from the plan in three ways:
  - It runs on a push to `macos-trial`: GitHub offers a hand-started run only for a workflow on the default branch.
  - It deletes itself from the checkout before testing, or `make test-workflows` would check it as one of the wiki's.
  - It has two jobs, one per TeX Live route (BasicTeX with `tlmgr`, and Homebrew's `texlive`). Each runs `make -k test` with macOS's `/usr/bin/make` (3.81), then with Homebrew's `gmake` (4.4.1).

  Homebrew's options, checked that day: `pandoc` 3.14, `python` 3.14.11 (gives `python3`), `git` 2.56.1, `make` 4.4.1 (installed as `gmake`), `texlive` 20260301, and the casks `basictex` 2026.0301 and `mactex-no-gui` 2026.0324 (which includes Ghostscript). Homebrew builds its packages for Apple Silicon only.

  The trial workflow differs from the wiki's on purpose, so the fork's Debian *Build* failed on every push to `macos-trial`: once on its first line, which named a step of this plan (`check_text.py --code`, rightly: code may not cite the plan; reworded), and once on `make test-workflows` ("Error: no container image; every job runs in DEBIAN_IMAGE."). Neither affects `main`; both ended with the branch.
- **macOS, first run** (run 50028465487):
  - The `texlive` job never ran: "The job was not acquired by Runner of type hosted even after multiple attempts", with GitHub's notice "Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times."
  - The BasicTeX job ran on macOS 26.7.3, arm64. Before Homebrew: `/usr/bin/make` 3.81, and Homebrew's `python3` already first on the PATH, ahead of macOS's own 3.9.6 (`/usr/bin/python3`).
  - **BasicTeX alone lacks only `tikz-cd.sty` and `dvisvgm`.** Of the `tlmgr install` list, `amsfonts amsmath cm dvips pgf xcolor` were "already present".
  - Versions: Pandoc 3.14, Python 3.15.2, LuaTeX 1.24.0 (TeX Live 2026), dvisvgm 3.6, make 3.81 and 4.4.1, Git 2.56.1. TeX's programs are in `/Library/TeX/texbin`; the cask says to open a new terminal, or run `eval "$(/usr/libexec/path_helper)"`.
  - Both makes gave the same result: 335 checks passed with each, with the same failures; only make's own messages were worded differently. So **the Makefile works with make 3.81**. The failures had two causes; the rest followed from the build stopping:
    - **Ghostscript:** 13 pages failed with "processing of PostScript specials is disabled (Ghostscript not found)" and "WARNING: 1 PostScript special ignored. The resulting SVG might look wrong." dvisvgm needs Ghostscript's library for the PostScript that some diagrams contain. Debian's `dvisvgm` depends on `libgs10`, and Fedora, openSUSE and Arch evidently pulled it in too, so no list named it. BasicTeX has no Ghostscript; MacTeX installs it. The diagram tests passed, since none of their diagrams contains PostScript. The build also reported it wrongly, as "Error: Pandoc warned about the page:" with the fix for a formula: it blamed the page for a gap in the installation, as `xcolor.sty` did on Arch.
    - **The sandbox, `/proc/self/environ`:** "reads the environment as a file" got LaTeX's "File `/proc/self/environ.tex' not found" instead of the sandbox's refusal. macOS has no `/proc`, and the sandbox's `find_read_file` looked a file up before applying its rule, so a missing file got "not found" without a refusal. Nothing leaked, since the file doesn't exist. But it meant the sandbox refused a path outside only if the file existed, so a diagram could find out whether a file exists (`\IfFileExists`). Minor: only the person building sees the result.
- **Decided (the maintainer, 2026-12-17): fix both,** on `main`, tested by the next macOS run. A: the sandbox refuses a path outside before looking it up. B: Ghostscript becomes a requirement that the build checks, and its absence is reported as an installation problem.
- **Found while fixing A,** probing outside the wiki (Debian 13, LuaTeX 1.18.0, the sandbox as pushed in `b483a89`). The sandbox wrapped TeX's file callback and Lua's file functions, but not the rest of LuaTeX. Under it, a diagram could:
  - **read any file with MetaPost** (`mplib`): `input <path>` read a test file outside the folder, and its text appeared in MetaPost's messages; `readfrom` returns a line exactly;
  - **read the environment through a second kpathsea instance:** `kpse.new("luatex"):var_value("HOME")` gave `/home/gkorpal`, and `:expand_var("$USER")` gave `gkorpal`; `kpse.find_file("$HOME/.bashrc")` also expands variables in names;
  - **look up paths outside, and read a file's size and date,** with `kpse.find_file`, `kpse.lookup` and `kpse.readable_file`, and with LaTeX's own file functions. expl3 keeps its own copies of `kpse.find_file`, `io.open` and `lfs.attributes`, taken before the sandbox wraps them (`expl3.lua`, lines 46 and 95). It publishes them as `ltx.utils.filesize`, `filemoddate`, `filedump` and `filemd5sum`, and as the primitives `\tex_filesize:D` (which `\IfFileExists` uses) and `\tex_filemoddate:D`. A file's bytes stayed out of reach: `filedump` and `filemd5sum` read with `io.open`, which `--safer` forbids, and gave nothing;
  - **open files by path** with `img`, `pdfe`, `fontloader` and `zip`.

  Not possible: the network (`require("socket")` is refused, by `--safer`). So whatever a diagram read could reach someone only through its SVG or its error message, for example a maintainer quoting a local build's error in a review. The risk was mainly to maintainers, who build pull requests on their own computers (*Reviewing a PR*); `build.py` then passed its whole environment to Pandoc, and so to LaTeX (since narrowed, below).

  The session fixed these as part of A, judging them the same rule (refuse what lies outside before any lookup); **confirmed by the maintainer** (2026-12-18, after reading the changes, running the attack tests, and seeing them fail on the old code). The fixes:
  - names holding `~` or `$` are refused, as reading the environment;
  - a path outside is refused before any lookup;
  - `kpse.find_file`, `kpse.lookup` and `kpse.readable_file` are checked as TeX's lookups are; `kpse.new` refuses; `kpse.init_prog` and `kpse.set_program_name` are removed;
  - `mplib`, `img`, `pdfe`, `epdf`, `fontloader` and `zip` refuse, with "Diagrams may not use MetaPost, images, PDF files, font files or zip archives.";
  - expl3's four `ltx.utils` file functions are checked, and `\tex_filesize:D` and `\tex_filemoddate:D` call the checked ones.

  Of the code a diagram loads, only `expl3.lua` calls a `kpse` function at run time, and TikZ uses none of these libraries.
- **Tests for A:** 11 new cases in `files.md`: an outside path that doesn't exist; `\IfFileExists` outside; `kpse.find_file`; `ltx.utils.filesize`; MetaPost, with a control proving it reads the file without the sandbox; `img`, `pdfe`, `fontloader` and `zip`; a second kpathsea; `$HOME` in a name. All 11 failed against the sandbox as it was, and pass with the fix. The site rebuilt with both sandboxes is identical, all 122 diagrams. `make test` and `make lint-code` pass on Debian 13.
- **Done for B** (superseded the same day: with PostScript off, Ghostscript isn't needed; see the dvisvgm finding below): `has_ghostscript` (does `dvisvgm --list-specials` list `ps`?) is part of the build's up-front check (`ghostscript_problem`). `warning_problem` reports dvisvgm's "Ghostscript not found" as an installation problem pointing to README.md. Both are tested, with two stand-in `dvisvgm` programs and a control. README.md's *Requirements* and *Troubleshooting* and SECURITY.md (*Diagrams*) are updated. The second macOS run confirmed that `dvisvgm --list-specials` leaves `ps` out without Ghostscript.
- **Decided (the maintainer, 2026-12-17): a smaller environment for Pandoc, and so for LaTeX and dvisvgm,** as a second layer should the sandbox miss another way to read the environment. `build.py` used to pass all of `os.environ`; it now passes `tool_environment(os.environ)`: `TOOL_ENVIRONMENT` in `site/build.py`, the names starting `LC_` or `TEXMF`, and the build's own `WIKI_ROOT`, `TIKZ_CACHE`, `PAGE_ROOT` and `PAGE_SOURCE`, the only other variables the filters read. Git and the build itself keep the full environment, since they run no diagram.
  - Left out with everything else: kpathsea's other variables, such as `TEXINPUTS` (README.md, *Troubleshooting*, says to use a `TEXMF…` variable), and `openout_any`. Dropping `openout_any` changes nothing: `-cnf-line` wins over the environment, so with `openout_any=a` set, `kpsewhich -cnf-line=openout_any=p -var-value=openout_any` still says `p`.
  - Tested in `test_diagrams.py` (tokens, `SSH_AUTH_SOCK`, `openout_any` and `TEXINPUTS` dropped; the tools' settings kept). `make test` and `make lint-code` pass on Debian 13, and the third macOS run passed, so nothing the programs need was dropped there. Other systems are tried again in each yearly window.
- **macOS, second run** (run 50036815709, commit `4419c7a`: fixes A and B, not yet the smaller environment):
  - BasicTeX: **everything passed with both makes**, the sandbox's cases included, fix A's on a system without `/proc`. Before Ghostscript was installed, `dvisvgm -l` listed no `ps`, and `make build` stopped with the new check: "Error: dvisvgm can't find Ghostscript, which it needs for the PostScript in some diagrams." / "Fix: install Ghostscript (README.md, "Requirements"), then build again."
  - After `brew install ghostscript` (10.08.0, 11 dependencies), TeX Live's `dvisvgm` still didn't find it; with `LIBGS=/opt/homebrew/lib/libgs.dylib` it did (`ps` listed). So the BasicTeX route needs `LIBGS` in the shell's profile. Of TeX Live's packages, `tlmgr install tikz-cd dvisvgm` was enough, as the first run showed; Ghostscript and `LIBGS` come on top.
  - **make's minimum goes back to 3.81** under the rule above, since macOS's own make passed (README.md, *Requirements*).
  - Homebrew's `texlive` (20260301, 191,389 files) has **no `dvisvgm`**: the build said "Error: dvisvgm was not found (looked for 'dvisvgm')." Homebrew has a separate `dvisvgm` formula (3.7, depending on `ghostscript` and `texlive`), added for the next run. The test with macOS's make was skipped in that job, because the versions step had failed before it.
- **macOS, third run** (run 50041598514, commit `77d7fc4`: the smaller environment, and Homebrew's `dvisvgm`): **both jobs passed `make test` with both makes.**
  - BasicTeX: Pandoc 3.14, Python 3.15.3, TeX Live 2026, TeX Live's dvisvgm 3.6. It again needed `LIBGS`, which reached it through `TOOL_ENVIRONMENT`.
  - Homebrew's `texlive dvisvgm`: TeX Live 2026 (Homebrew's build) and Homebrew's dvisvgm 3.6.1, which finds Homebrew's Ghostscript (10.08.0) by itself. `texlive` is 2.2 GB to download and 4.6 GB installed.
  - Python 3.15 and Git were already on GitHub's machine (Homebrew said "already installed"); a new Mac wouldn't have them.
  - README.md's *Install* gives both routes, under *macOS*.
- **Decided (the maintainer, 2026-12-17): TeX Live 2024 or later** (`MIN_TEXLIVE`), because TeX Live 2017 to 2023 shipped LuaTeX releases (1.04 to 1.16) that let a TeX file run commands with shell escape off ([CVE-2023-32700](https://nvd.nist.gov/vuln/detail/cve-2023-32700)) and reach the network by default ([CVE-2023-32668](https://nvd.nist.gov/vuln/detail/cve-2023-32668)), both fixed in LuaTeX 1.17.0. Checking LuaTeX's own version instead, which would have kept Ubuntu 24.04 (TeX Live 2023 with LuaTeX 1.17.0), was offered and not chosen. So Ubuntu 24.04 is no longer supported: README.md says 26.04 or later. Its trial stays above: Pandoc 3.1.3, Python 3.12 and Git 2.43 are still its versions.
- **Decided (the maintainer, 2026-12-17): a known flaw changes a minimum only if it applies to how the wiki uses the tool,** checked in a monthly review (*Security review (monthly)*). Refusing every version with a published flaw can't work: Pandoc's CVE-2025-51591 has no fixed version, and Python and Git have several maintained branches whose fixes distributions backport without changing the version, so a version check would refuse Debian 13 itself. So Pandoc stays at 3.1.3 (its known flaws need options the build never uses), and TeX Live at 2024 (LuaTeX's apply).
- **Decided, then superseded the same day:** bubblewrap required for local builds, and macOS dropped, as macOS has no maintained operating-system sandbox. Superseded by step 12's container, which also runs on macOS; macOS stays supported, and bubblewrap leaves the plan.
- **Comprehension test** (asked by the maintainer, 2026-12-17, after finding odd English): three readers with no context (AI subagents) read README.md and SECURITY.md, the changed code's comments and messages, and these records, answered questions from the text alone, and listed every unclear passage. Fixed from their reports: the guides' new passages (the Windows bullet's punctuation, which macOS route to pick, what to do when Ghostscript is installed but not found, `TEXMFHOME` for `TEXINPUTS`); SECURITY.md's 400-word table cell, now *Diagrams*; comments that said more than the code does (the sandbox's early refusal covers absolute paths and `..`, not every path outside; `\tex_filedump:D` and `\tex_mdfivesum:D` rely on `--safer`); stale decisions and contradictions in these records, rewritten above. **A bug they found:** the checks before the build (`has_ghostscript`, `has_format`, `missing_tex_files`) ran with the full environment, while the build gives the tools the smaller one, so a check could pass and every page with PostScript then fail; they now run with `tool_environment`. `make test` and `make lint-code` pass on Debian 13.
- **Found 2026-12-17, while checking known attacks on the minimum versions: a diagram can run any command through dvisvgm.** TikZ's driver lets a diagram write PostScript (`\special{ps: …}`), and dvisvgm hands it to Ghostscript without Ghostscript's safe mode, after LaTeX has finished and outside the Lua sandbox. Probed on Debian 13 (dvisvgm 3.4.4), outside the wiki: PostScript read a file outside the folder without error, wrote a new file (`(path) (w) file`), and ran `touch` through Ghostscript's `%pipe%` device. `--safer`, shell escape off and the sandbox don't apply, since the command runs in dvisvgm. Present on `main` since diagrams moved to dvisvgm (step 2).
  - The wiki's diagrams don't need PostScript: the site built with dvisvgm limited to its raw-SVG and color handlers (`--no-specials=bgcolor,em,html,papersize,pdf,ps,tpic`) is identical to the current one, all 122 SVGs, once glyph numbering is set aside (the glyphs are listed in another order). Limiting dvisvgm that way would also mean Ghostscript never runs, so it would stop being a requirement.
  - **Decided (the maintainer, 2026-12-17; confirmed 2026-12-18, as for A): keep only the specials TikZ needs, and drop Ghostscript.** Found while doing it: dvisvgm 3.4.4 ignored `--no-specials` for PostScript when the list named four or more of its handlers (`bgcolor,em,html,ps` let `%pipe%` run; `ps` alone, or `em,html,ps`, didn't). Its current source parses the list correctly, so the bug is probably fixed upstream; worth reporting if it isn't. The "identical" result above held only for `ps` alone, which was tested first. So the fix doesn't rely on that option alone:
    - **An allowlist of specials, read from the DVI file** (`tikz.lua`, `dvi_specials` and `ALLOWED_SPECIALS`): before dvisvgm runs, the build walks the DVI's commands and refuses any `\special` but those TikZ and LaTeX write in the 13 diagrams: `dvisvgm:raw`, `dvisvgm:bbox`, `color push`, `color pop`, `papersize=`, and LaTeX's own `header=l3backend-dvips.pro`. The check runs in Pandoc's Lua, out of the diagram's reach.
    - **dvisvgm processes no PostScript** (`--no-specials=ps`, `ps` alone). So the one PostScript special that remains, LaTeX's header, is ignored too; a diagram may write files in its folder, where dvisvgm looks for that header first, so this matters.
    - Tests (`shell-escape.md`, `svg-check.md`): PostScript running a command and writing a file; a PostScript header of its own; `dvisvgm:img`; a PDF font map; `dvisvgm:rawdef`; and a diagram that writes its own `l3backend-dvips.pro` holding a command, which must stay harmless. All 7 failed against the old `tikz.lua`, and pass. The `<style>` case in `svg-check.md` now injects through `dvisvgm:raw`, so the SVG check is still tested. The site is identical, all 122 SVGs, glyph numbering aside.
    - **Ghostscript is no longer a requirement, nor are dvips's PostScript headers** (`tex.pro` and the others, needed only for PostScript: with `ps` off, dvisvgm asks for none): removed from `TEX_FILES`, README.md, the up-front check (`has_ghostscript`, `ghostscript_problem`), the build's message for dvisvgm's warning, and `LIBGS` from `TOOL_ENVIRONMENT`. dvisvgm's "Ghostscript not found" notice comes from its PostScript handler (`PsSpecialHandlerProxy.cpp`), which isn't registered with `ps` off. The Fedora and openSUSE lines keep `texlive-dvips` and README's macOS lines were tried with Ghostscript: they still work, and are trimmed when next tried. This supersedes fix B.

**How the move to LuaTeX was done** (step 11b, 2026-12-17, not yet committed):
- **Probes first** (Debian 13, LuaTeX 1.18.0): `--safer` removes `debug`, `io.popen` and reading with `io.open`, but `io.lines` still read the secret and `dofile` read it too, so the sandbox must wrap Lua's own functions. With `--lua=FILE`, LuaTeX ignored TeX Live's configuration ("system commands enabled" despite `-no-shell-escape`) and lost the file callback while loading, so the sandbox is loaded instead by the diagram's first line, `\directlua{dofile("tikz-sandbox.lua")}`, before LaTeX's preamble and the contributor's TikZ, through LaTeX's own `luatexbase`. A traced tikz-cd diagram read 103 files, all from its folder and TeX Live's trees, and none through Lua. LuaTeX's `io.open` already obeys `openout_any = p` for writing. Without `luaotfload` (Debian's packages don't install it), LuaLaTeX falls back from Computer Modern to Latin Modern for text (`lmr10` in place of `cmr10`), hence the pinned font.
- **`site/filters/tikz-sandbox.lua`** (new, written from scratch): reading only from the diagram's folder and `$TEXMF`, writing only in the folder, from TeX (`find_read_file`) and from Lua (`io.open`, `io.lines`, `loadfile`, `dofile`, `load` as text only, `require`, `lfs`); no environment (`os.getenv`, `os.env`, kpathsea's variables but `TEXMF…`), no commands, links or folders, and a lock on the callback (`luatexbase` and `callback.register`). Each refusal is a TeX error with its own message.
- **`tikz.lua`:** `dvilualatex` with `--safer`, the sandbox copied into the diagram's folder, the text font pinned, the sandbox in the cache key; a Lua error in a diagram is now quoted (LuaTeX reports it only as "==> Fatal error occurred"). `build.py`, the Makefile (`LATEX = dvilualatex`; luacheck knows `PANDOC_SCRIPT_FILE`) and the test follow.
- **Tests** (`site/tests/diagrams/files.md`, `shell-escape.md`): 21 attack cases, each refused with its own message, and controls proving that the files are readable without the protection; `\write18`, which LuaTeX doesn't run, checked as `expect="harmless"` (nothing ran). All diagram tests, `make test` and `make lint-code` pass on Debian 13.
- **Output:** the site rebuilt from an empty cache in 9.3 s; all 122 diagrams identical to pdfTeX's, glyph numbering aside.
- **Documentation:** SECURITY.md (*A diagram's TikZ*), README.md (*Requirements*, *What TeX Live must hold*, the variables), `site/README.md`, *Toolchain review* and the *Diagrams* decision.

**Decided after the Fedora trial** (the maintainer, 2026-12-17):
- **No Overleaf,** anywhere: the guides, the messages and the decision records.
- **Contributors aren't told about the engine.** For the wiki's packages, TikZ is the same under pdfLaTeX and LuaLaTeX, so messages say only what to fix (`TEX_FIX` in `tikz.lua`, `too_slow` and the maths warning in `build.py`), and STYLE.md says only that a diagram draws and can't read files, the environment or commands.
- **README.md's *Requirements* and *Install*, streamlined:** the tools; one sentence on what TeX Live must hold; *Install* lists only the systems tried (Debian 13, with WSL and Chromebooks; Fedora 45), each with the line that passed `make test`, and one paragraph for the rest (search by file, Repology, report back in an issue). *Quick start* clones the wiki itself; contributing clones one's fork, as CONTRIBUTING.md says.
- **A borrowed assumption whose scheme has no page yet** names the scheme and says `TODO: link its page once written` (STYLE.md, *Page structure*), in place of the old rule, a link to a draft, since drafts are gone. Rejected: linking the paper (against *Linked and compared*), or the name alone (nothing marks the gap).
- **A writing pass** over README.md, CONTRIBUTING.md and STYLE.md: repeated passages removed (the browser section's second explanation of forks, "tested on Debian" twice, the squash merge said twice), long steps split (*Open a pull request* has five steps now), and American "math", "pull request" not "PR", plain words for "e.g." and "i.e.".

**Decided after the openSUSE trial** (the maintainer, 2026-12-17):
- **Pandoc's math option is asked of Pandoc.** Pandoc 3.11 (2026-08-28) replaced `--mathml` and four other flags with one option, `--math-method`, and made MathML its default (issue #11751: MathML is "evergreen" in browsers, so "it's time"); `--mathml` still works but warns, and the build stops on any warning. Pandoc 3.1.11 (Debian 13) knows only `--mathml`. So `build.py` asks Pandoc once whether it takes `--math-method=mathml`, and uses it if so, `--mathml` otherwise; the option stays explicit, so a later change of default can't change the pages. When the oldest Pandoc the wiki supports is 3.11 or later, the old branch goes.
- **The math workarounds get controls**, like the brackets' one: each shows whether this Pandoc still needs its fix. A control that finds a fix no longer needed is a note, not a failure, since the fix still gives the right result and the oldest supported Pandoc may still need it.
- **How it was done:** `math_option` in `site/build.py`, used by all three Pandoc calls there and by `test_maths.py`. The first probe, `pandoc --math-method=mathml --version`, was wrong: Pandoc 3.1.11 answers `--version` before it checks the other options, exits 0, and so seemed to take the new option; `make test-maths` on Debian caught it at once ("Unknown option --math-method"). The probe now converts one formula. `test_maths.py` checks `math_option` with two stand-in Pandocs, and its own conversions use it, so each system's real Pandoc tests the probe too. All four math fixes' controls passed under Pandoc 3.14 on openSUSE (the fixes are all still needed); a control that fails now prints a note instead of failing. `make test` and `make lint-code` pass on Debian 13.
- **The yearly window tries only Debian and openSUSE Tumbleweed** (*Upgrades*, step 7); the other systems in README.md are tried again only when a contributor reports a problem. (Changed the same day, during the Arch trial: Debian and **Arch**, whose `pacman -F` searches by file without setup and whose WSL image runs as root; and Debian testing in a year when a new Debian is due, since it becomes that Debian and uses the same package line. Considered: Kali, built on Debian testing, which adds only its own tools.)

*Brief for step 11.* The audience is an isogeny researcher with no experience of GitHub or of building websites.

Problems found in the current text, to fix:

- ~~**`index.md`, the opening paragraph**~~ (settled in step 10b's trial: the maintainer's wording, in the trial card) (kept as it is in step 9): it says what the site claims to be, not what a reader will find, and "open-source" is an odd word for writing under CC BY. Revisit it with the maintainer.
- **`index.md`, *Cryptographic Schemes*:** nothing explains how to read the lists: that an unlinked name has no page yet, and that a range such as "(2011–2022)" means published, then broken. Add one line under the legend.
- **`index.md`, *Getting Started*:**
  - The same pattern repeats ("If you are not familiar … we recommend", "You may also benefit", "You may also find", "consider joining"), with "you" used throughout.
  - ~~The heading reads like "how to start contributing".~~ (The maintainer keeps *Getting Started*, step 10b.)
- **`index.md`, *Contributing*:** (its first sentence, written in step 9, stays as its first point)
  - It doesn't say where *Report an issue* and *Edit this page* are on a page: the right-hand column on wide screens, the end of the page on narrow ones.
  - Its only link goes to a guide that starts with command-line setup.
- **CONTRIBUTING.md:**
  - It assumes Git, npm, Quarto and Python are installed.
  - It uses jargon without explaining it: fork, clone, upstream, branch, PR, CI, lint, artifact, *Checks* tab, rebase, `--force-with-lease`, squash, frontmatter, draft.
  - "Fill in the template" is ambiguous. It means the PR description GitHub pre-fills from `.github/pull_request_template.md`, but it reads like the page template.
  - "Download the site-preview artifact from the Checks tab" is unclear, and the artifact is being dropped.
  - Spelling is British.

Approved wording for *Getting Started* (2026-12-16, in step 10b's trial; it replaces a terser draft headed *Background*, which the maintainer found off). Keep the links and their order, adding any community or school entries made since:

> Readers new to cryptographic schemes can start with [Mike Rosulek's book](https://joyofcryptography.com/), and with [Steven Galbraith's book](https://www.math.auckland.ac.nz/~sgal018/crypto-book/crypto-book.html) for the underlying mathematics. PhD theses in this area, such as those in [this list](https://github.com/GiacomoPope/maths-theses) curated by Giacomo Pope, are another way in.
>
> For lectures, past schools have recordings and notes: [Bristol 2020](https://isogenyschool2020.co.uk/schedule/), [ANTS 2020](https://www.youtube.com/@ANTSSummerSchool/videos), [PCMI 2022](https://www.youtube.com/playlist?list=PLldN_DpkXL3amFV76Dmimhbrm0MYa4d32), [IPAM 2022](https://www.youtube.com/playlist?list=PLHyI3Fbmv0SdibCMJcJFBZPARwec6fPnQ), [VaNTAGe 2022](https://www.youtube.com/playlist?list=PLo3uxbU5v05z8XnaEeNYI_xbn_IrvgLvJ), [CIMPA 2024](https://www.youtube.com/playlist?list=PLLxG_np9o-2fSsZcOq0woYWBxbiSFy1qI), [SLMath 2024](https://www.slmath.org/summer-schools/1068#schedule_notes), [PQCSA 2025](https://www.youtube.com/playlist?list=PLiHaXFHjrqYcvzIxFEo118XCzxI-KSctT), and [AWS 2026](https://swc-math.github.io/aws/2026/index.html).
>
> To meet the community, readers can join activities such as the [Isogeny Club](https://isogeny.club/), [Leuven Isogeny Days](https://www.esat.kuleuven.be/cosic/projects/isocrypt/workshops/), [BIRS workshops](https://www.birs.ca/events/2025/5-day-workshops/25w5500), [BRISONS](https://brisons.github.io/) and [Swissogeny Day](https://swissogeny.github.io/).

Outline for the home page's *Contributing* section, framed by task:

- **Who and what:** the wiki is maintained by the isogeny-crypto organization and written by its contributors. Each change is checked against the cited papers by the person who submits it, who takes responsibility for it. A free GitHub account is needed.
- **Small changes need only a browser:** report an error (*Report an issue*), or correct or improve a page and add *Progress* entries (*Edit this page*). Say where those links sit in the final layout.
- **Writing a page or adding a scheme:** the browser or a local setup, with what each gives.
- **For anything bigger than a fix:** it helps to open an issue first saying what you plan.
- **Links:** CONTRIBUTING.md (the steps) and STYLE.md (what a page contains).

Outline for CONTRIBUTING.md:

1. **Ways to contribute:** a table of task → route.
2. **Before you start:** a GitHub account, and a link to GitHub's glossary.
3. **In the browser:**
   - one-time fork setup: fork, enable Actions, set Pages' source to "GitHub Actions";
   - edit a file, or add one;
   - open your preview link;
   - open the PR, explaining each field of the PR template;
   - the first-run approval wait;
   - making changes after review, on the same branch;
   - syncing the fork.
4. **On your computer:** requirements, Debian commands with official links for other systems, fork, clone and branch, the `make` commands, push, PR.
5. **Adding a scheme.**
6. **Pull requests and review:** squash merging, and what reviewers check.
7. **Authorship and AI:** the rules and their consequences.
8. **Getting help:** a blank issue; an unfinished PR is fine.
9. **Scope.**
10. **Bibliography.**
11. **Home-page lists.**
12. **Home-page links.**
13. **Don't edit.**

Outline for STYLE.md:

- **Page structure,** including the minimum: the Overview, with unwritten sections reading `TODO`.
- **Writing.**
- **Math and diagrams:** LaTeX math, TikZ with `tikz-cd` and the AMS fonts, and required `fig-alt`. The old `\mathfrak` restriction goes if step 2 confirms the fonts work.
- **Links and citations.**
- ***Progress*:** bullets only, and anyone may add one.
- **The page checklist.**

GitHub templates:

- **PR template:** fields *Change*, *Source* and *Preview link*. Checkboxes: the checks pass; every statement was verified against the cited papers and I take responsibility for it; diagrams have meaningful `fig-alt`; I checked the preview.
- ***Propose a scheme*:** its last checkbox becomes "I'll add it myself" or "Please add it for me".
- ~~**Delete** `work-on-page.yml`.~~ (done in step 10b)
- **Leave** *Report an error* as it is.


**12. A container for local work** (decided 2026-12-17, by the maintainer, after step 11b)

*Why:* whoever builds a pull request runs its code: its TeX, and any change it makes to the build's own code (`Makefile`, `site/`). *Reviewing a PR* step 7 does that on the maintainer's computer. Patching the diagram sandbox can't make it safe: step 11b found five kinds of gap in it in a week, one a way to run any command. arXiv compiles submissions inside containers too ([arXiv/submission-tools](https://github.com/arXiv/submission-tools)). The goal: if malicious code runs, it does no harm, and the build shows it.

Decided:
- **One local route for everyone:** Git, make and a container tool; the image holds Pandoc, Python, TeX Live and the rest. README.md keeps the Debian package line as an alternative for building one's own pages outside the container.
- **The image is built locally** from a Containerfile in the repository: CI's pinned Debian image (`DEBIAN_IMAGE`) plus `DEBIAN_PACKAGES`. CI builds from the same file, so local builds and CI are the same.

Decided 2026-12-18, after comparing the tools (the maintainer: "user-friendly, robust and well supported"):
- **Podman, and Docker also works.** The guides name Podman: free and open source on every system, rootless by default (an escape lands as the user, not root), and packaged by every Linux distribution. The Makefile uses `podman` if it is installed, else `docker`, so Docker users run the same commands. Considered: Docker Engine (its service runs as root, and the `docker` group equals root), Docker Desktop (easiest installer, but not open source, and paid for larger organizations, which may include universities), Rancher Desktop (free, a smaller community), Colima (macOS only).
- **Windows and macOS use the desktop app,** Podman Desktop (or Docker Desktop for Docker users), which runs its own Linux virtual machine: an escape from the container lands in that machine, not on the computer.
- **No VS Code Dev Containers, only `make` targets:** Dev Containers passes the user's Git credentials and SSH agent into the container by default, which is wrong for someone else's pull request. GitHub Codespaces is ruled out for reviews for the same reason: a codespace holds a token with the user's access to the repository.
- **`make review N` refuses to build without a container,** and says how to install one. The Debian alternative is for one's own pages only.
- **How development works** (planned, 2026-12-18; step 12 confirms it): the editor stays on the computer, VS Code or any other, as now; only the `make` targets run inside the container. For one's own work, the checkout is shared into the container read-write, so edits show at once, and `make preview` serves on `localhost:8000`. The code tools (`DEBIAN_PACKAGES_CODE`) are in the image too, so `make lint-code` matches CI without installing them. An editor's own helpers (Python and Lua extensions) may use whatever is installed on the computer; the checks that count are `make test` and `make lint-code`. For someone else's pull request, `make review N` shares its files read-only and without `.git`, and writes to throwaway folders.

Open, for this step to try and settle: how Windows users run Git and `make` beside Podman Desktop (Git for Windows' Bash, `make` from winget, or WSL), the simplest that works; file ownership in the checkout with rootless Podman (`--userns=keep-id`); Podman Desktop's virtual machine on macOS (memory, speed of the shared folder); how CI builds from the Containerfile (Podman on the runner, in place of `container:`) while staying pinned; how often the image is rebuilt for Debian's security updates (with the monthly *Security review*); and the container tool's own flaws in that review; **the AI assistant in the container too** (decided 2026-12-18 that AI is an attack vector: it can write harmful code, be steered by what it reads, and run commands with the maintainer's access), so that its commands can't reach the maintainer's credentials, with network access only for the AI service; and how a maintainer gets the Claude Code permission rules that deny Git and `gh` writes (`.claude/settings.json`, ignored by Git, so each maintainer keeps their own copy: 137 rules on the lead maintainer's computer, added 2026-12-18 and seen to refuse `git tag --list`).

1. Check the decided tools against their current releases and support, on Linux, Windows and macOS.
2. The Containerfile and `make image`; every `make` target runs inside the container, and `make preview` serves on `localhost:8000`.
3. `make review N`, run from `main`'s Makefile, never the pull request's: the pull request's files read-only and without `.git` (from `git archive`, so nothing can plant a Git hook), the built site and the diagram cache in throwaway folders, no network, no home folder, SSH agent, tokens or environment, an unprivileged user, limits on memory, processes and time, and the container removed afterwards.
4. CI builds from the same Containerfile.
5. **A scope check:** CI fails a contributor's pull request that touches files other than pages, `references.bib` and `schemes.yml`, so a change to the build's code is caught by a check, not only by a reviewer's eye.
6. SECURITY.md: the container as the boundary, and a recovery checklist (what to do if malicious code may have run: revoke tokens, check recent pushes).
7. README.md's *Install*, CONTRIBUTING.md's *On your computer* and *Reviewing a PR* step 7 rewritten, then tried from scratch as in step 11a, on Linux, WSL and macOS.
8. Kept as inner layers: the sandbox, the `\special` allowlist, the smaller environment and the output allowlists, with their tests. Superseded: bubblewrap, and the per-system install lines (their trials stay in the trial log).

**Done when:** no documented route builds someone else's code outside the container, the trial passes on the three systems, and the maintainer has reviewed it.

**13. Launch** (maintainer, with the session's checklist)

*Why:* these are the launch gate's remaining items, plus tidying up. The attacks come first, once everything that can be done in theory is done (step 10a).

0. **Attack and harden.** Independent agents, starting with no context from these sessions, try to break the system through each entry point in `SECURITY.md`. They report findings with proposed tests and change nothing; attacks run only on temporary copies, as the lint tests do. Each real finding is fixed with a test before the launch goes on, and `SECURITY.md` is updated.
   - **The container first, then the diagram sandbox** (the maintainer, 2026-12-17): the agents try to escape step 12's container (its mounts, the network, the environment, leaving something behind in the checkout, `.git` or the cache), then attack `tikz-sandbox.lua`, LuaTeX's libraries and every program a diagram reaches (LaTeX, dvisvgm and what they load). The sandbox is the wiki's own code, written in step 11b, and one hour of probing found five kinds of gap in it, one a way to run any command (*Trial log (step 11b, other systems)*).
1. A ruleset protecting `main` (*Settings → Rules → Rulesets → New branch ruleset*), as GitHub now recommends over classic branch protection:
   - name `main`, enforcement *Active*, target the default branch;
   - bypass list: *Repository admin*, so the lead maintainer can still push while they are the only maintainer (*Maintainers*);
   - rules: *Restrict deletions*; *Block force pushes*; *Require a pull request before merging* with 1 approval, allowed merge method *Squash*; *Require status checks to pass* with `Build` and `Authorship` (the jobs' names in `build.yml` and `authorship.yml`, changed in step 10a), each from GitHub Actions.
   - Then *Launch checklist*: tick "Branch protection on `main` enabled".
2. Turn on Dependabot security updates. (The `claimed` label was deleted in step 10.)
3. *Settings → Environments → github-pages → Deployment branches:* check it is `main` only (GitHub's default; step 7).
4. Delete the `gh-pages` branch once the new deployment has been confirmed.
5. Submit a Software Heritage save request.
6. Move the yearly-window checklist, and the decisions and findings still relevant, into permanent sections. Then delete this plan.
7. Announce.

**Done when:** contributions are open.

## Accessibility checklist (manual)

The checks in `make test` find only part of accessibility problems (target: WCAG 2.2, level AA). Run this in step 10b and in each yearly upgrade window, on `make preview`, in light and dark mode:

1. **Keyboard only:** every link, the search, the menu and the switch work with Tab, Enter and Escape, with a visible focus outline that nothing covers. A wide formula that scrolls can be reached with Tab and scrolled with the arrow keys.
2. **Screen readers:** NVDA with Firefox, Narrator with Edge, VoiceOver with Safari, and JAWS if available, on the home page and one scheme page: headings, the discs' labels, a diagram's text, search results being announced, and a formula: record whether each reads the MathML as maths.
3. **Zoom and reflow:** at 320 px wide, and at 400% zoom on a desktop, nothing scrolls sideways except wide formulas, tables and diagrams, and nothing is cut off.
4. **Windows contrast themes** (Settings → Accessibility → Contrast themes), in Edge: text, links, the discs and the diagrams stay visible.
5. **Color blindness:** Edge's DevTools → Rendering → *Emulate vision deficiencies*, each kind: the discs and the diagrams' colors stay distinct.
6. **Target sizes:** links in lists, the switch and the menu button are at least 24 × 24 px, or spaced so (WCAG 2.5.8).

## Upgrades

Once a year, in December, on a branch, with a diff of the built site before and after (`make build OUT=before` on `main`, then on the branch, and `diff -r before docs`). Dependabot opens security updates of the actions at any time (`.github/dependabot.yml`); everything else waits for this window. Record what changed in the commit messages.

1. **Debian:** move `DEBIAN_IMAGE` in the Makefile to the current `debian:13` digest (Docker Hub), and the copies in `.github/workflows/` with it (`make test-workflows` checks them). When a new Debian stable is out (every two years; next in 2027), move to it, check each tool against *Requirements* in README.md, and fix what the newer linters flag.
2. **The actions:** move each pinned SHA in the workflows to the action's latest release, keeping Dependabot's version comment.
3. **`make lint-extra`'s tools:** update Biome, actionlint and zizmor to their latest releases, record each version and SHA-256 in the Makefile (`LINT_EXTRA`), run `make lint-extra`, and fix its findings.
4. **The font:** if Debian's `fonts-texgyre-math` has a new version, copy it into `site/fonts/` and update `PAGELLA_MATH_VERSION`.
5. **The workarounds** in *Known issues*: run `make test-maths` with the new Pandoc (a control that fails says a fix is no longer needed), try dvisvgm's whole `--optimize`, and check search by hand.
6. **Run** `make test`, `make lint-code` and `make lint-extra`, and look through the diff of the built site.
7. **Other systems:** try Debian's line, and Arch's: Arch is a rolling release with the newest upstream versions, which shows early what is coming; in a year when a new Debian is due (2027, then every two years), also Debian testing, which becomes it. On a throwaway WSL distribution of each, install with its line, clone, `make test`. In README.md, update the system's entry: its line if it changed, and the version and tools it was tried with. Other systems in README.md are tried again only when a contributor reports a problem.
8. **By hand:** the *Accessibility checklist (manual)*, then the *Toolchain review*, and *Repository settings* against GitHub's settings.
9. **The archive:** submit a Software Heritage save request for the repository (https://archive.softwareheritage.org/save/).

## Security review (monthly)

Once a month, check the tools a build runs for new known flaws, and whether each applies to how the wiki uses the tool. One that applies raises the minimum (the Makefile's `MIN_…` and README.md's *Requirements*) or changes the build; one that doesn't is recorded below with the reason. The wiki can't avoid every known flaw, only those that reach it (decided 2026-12-17).

1. For Pandoc, Python, TeX Live's LuaTeX and dvisvgm, Git and make: look for flaws published since the last review, at [NVD](https://nvd.nist.gov/vuln/search), [OSV](https://osv.dev) and each project's security advisories, and at Debian's [security tracker](https://security-tracker.debian.org/tracker/) for Debian 13's packages, which CI uses.
2. For each one: does the wiki's build, or a maintainer's work on it, use the feature it needs? Read the advisory's conditions, not only its score.
3. Record it below: the date, the flaw, whether it applies, why, and what was done.

Checked 2026-12-17:
- LuaTeX [CVE-2023-32700](https://nvd.nist.gov/vuln/detail/cve-2023-32700) (commands with shell escape off) and [CVE-2023-32668](https://nvd.nist.gov/vuln/detail/cve-2023-32668) (the network on by default), LuaTeX 1.04 to 1.16, TeX Live 2017 to 2023: **apply**, as diagrams run LuaTeX. The minimum is TeX Live 2024.
- Pandoc [CVE-2023-35936](https://nvd.nist.gov/vuln/detail/CVE-2023-35936) and [CVE-2023-38745](https://nvd.nist.gov/vuln/detail/CVE-2023-38745), writing files through `--extract-media` or PDF output, fixed in 3.1.6: don't apply, as the build uses neither.
- Pandoc [CVE-2025-51591](https://ubuntu.com/security/CVE-2025-51591), fetching URLs it shouldn't, no fixed version: doesn't apply, as the build never asks Pandoc to fetch resources (no `--embed-resources`), and pages are read without raw HTML.
- Ghostscript's many `-dSAFER` bypasses: don't apply, as Ghostscript never runs (`--no-specials=ps`, *Trial log (step 11b, other systems)*).
- Python, Git, dvisvgm and make: not yet reviewed; the first monthly review does them.

## Toolchain review

Each December's upgrade window also asks whether a better tool has arrived. The tools below were chosen as the most stable route to the wiki's goal, information that stays available and readable for years with little upkeep (README.md, *Principles*). They are not fixed. The aim is to keep up with the technology and with accessibility, without sitting on the bleeding edge: once a better tool meets the criteria here, the wiki moves to it.

**What contributors write is the contract:** Markdown with `$…$` LaTeX maths, and TikZ. The tools beneath can change. LaTeX maths is the input of every system that shows maths on the web (Wikipedia, GitHub, MathJax, KaTeX); MathML, which browsers display, is an output format nobody writes by hand. TikZ is the hard part to write, but visual editors produce it (quiver for `tikz-cd`, Mathcha), and a paper's own figures are usually written in it.

| Need | Tool | Why nothing smaller |
|---|---|---|
| Markdown, citations, TeX maths → HTML with MathML | Pandoc | Other site generators (Hugo, Zola, Jekyll) need separate tools for maths and diagrams, so they add tools rather than remove them. |
| TikZ diagrams → SVG | TeX Live (LuaTeX's `dvilualatex`) and dvisvgm | TikZ is a TeX program: anything that draws TikZ runs TeX. |
| Checks, the search index, bibliography tools | Python, standard library only | Lua inside Pandoc has no HTML parser, web requests or web server. |
| Commands; page credits | GNU make; Git | |

**TeX engines.** Diagrams use `dvilualatex` (LuaTeX, writing DVI for dvisvgm) since 2026-12, for one reason: LuaTeX lets the wiki decide which files a diagram may read, through its file callbacks and by wrapping Lua's own file functions (`site/filters/tikz-sandbox.lua`). pdfTeX and XeTeX can't: their only restriction, `openin_any`, became a no-op in TeX Live 2026, and pdfTeX also reads any file with `\pdffiledump` and the like. The text font is pinned to Computer Modern (OT1, `cmr`), so diagrams look as they did under pdfTeX: all 122 diagrams on the site were identical, glyph numbering aside. ConTeXt is a different macro system from LaTeX, which contributors don't use; it has a sandbox of its own, but no `amsmath`.

**Workarounds,** each with a test that fails once the tool no longer needs it (*Known issues*): the maths rewrites in `site/filters/maths.lua`, `site/filters/biblinks.lua`, and the dvisvgm optimizer setting in `site/filters/tikz.lua`.

**Considered and not chosen** (checked 2026-12-16):
- **Typst** (0.15, June 2026). One program could replace Pandoc, TeX and dvisvgm, and it can neither run commands nor read files outside the project, so the diagram sandbox would largely go. Against it, for now: its HTML and multi-page export are experimental, behind feature flags; it is before 1.0; it isn't packaged in Debian; its MathML output is new, and its own announcement says rendering varies between browsers; and contributors would write Typst maths and CeTZ or fletcher diagrams instead of the LaTeX and TikZ the field uses. One company leads it.
  - Revisit when all of these hold: (1) HTML and multi-page export are stable; (2) version 1.0, or a promise of compatibility; (3) it is packaged in Debian stable; (4) its MathML is at least as good as Pandoc's; (5) a real share of the isogeny community writes in Typst.
  - How a move would go: Pandoc writes Typst from the pages, maths included, so they convert mechanically. The template, CSS, search and checks work on Markdown and HTML, so most of `site/` carries over. The diagrams would be redrawn, or kept in TeX.
- **Quarto,** which built the site until 2026: about 442 MB, not packaged in Debian, several releases a year, and the site used a small part of it.
- **Forester** (6.0, November 2026), a tool for "forests" of small, linked mathematical notes: its own markup language, installed with OCaml's opam, not packaged in Debian, frequent major versions, two maintainers. Its diagrams go through LaTeX and dvisvgm, as ours do.
- **MyST** (Jupyter Book 2): Markdown with LaTeX maths and citations, as here, but it runs on Node.
- **Diagrams without TeX:** Mermaid (no commutative diagrams; Node), Graphviz (labels can't be real maths), Penrose (a research project; Node), drawing programs such as Inkscape or draw.io (not text, so a change can't be reviewed or checked), JavaScript libraries (pages must work without JavaScript).
- **Nix:** exact versions on every system, but a stable nixpkgs release is supported for about 7 months, against 3 to 5 years for Debian stable, and contributors and maintainers would have to learn its language. At most, it could later be one more untested install route. The build depends on the versions in README.md's requirements, not on Debian: any system that supplies them can build the wiki.

**A further layer, not used:** bubblewrap (Debian package `bubblewrap`) could run LaTeX in a view of the file system holding only its folder and TeX Live, with no network, whatever TeX does (noted 2026-12-17, when diagrams moved to LuaTeX's sandbox). Its cost is a few milliseconds a diagram; against it, it is Linux only, and Docker's default rules and Ubuntu 24.04's restrictions on user namespaces would most likely refuse it inside CI's container unless the container were loosened. Worth trying for maintainers' own computers, where a reviewer builds others' pull requests.

**Changing a tool.** A new tool is adopted only if it removes more than it adds (tools, code of our own, or what contributors must learn), keeps or improves accessibility, and is tried in a maintainer's fork with a diff of the output, as in any upgrade.

## Moving off GitHub

Written in step 7. The build, the checks and the output need only the tools in the Makefile's pins, and run anywhere. To move to another host:

1. Rewrite the three workflows in `.github/workflows/` in the new host's format. Each says only: start `DEBIAN_IMAGE`, install `DEBIAN_PACKAGES`, run `make test` (and `make check-external` monthly), and publish `docs/`. GitLab CI and Forgejo Actions run jobs in a container image, as these do.
2. Drop or replace the GitHub-only parts:
   - the username lookup for the credits (`make profiles`; without it, the credits show git names);
   - the authorship check's API layer (`site/tools/github_authorship.py`; `make check-authorship` stays);
   - Pages deployment, the Summary page, Dependabot (`.github/dependabot.yml`), the issue forms and the PR template (`.github/`).
3. Change the site's and the repository's addresses: `SITE_URL`, `REPO` and `REPO_URL` in `site/tools/wiki.py`, and the rule for links that leave the wiki in `site/css/style.css`. `grep -rn isogeny-crypto site` finds them.
4. Update `site/tests/test_workflows.py`, which reads `.github/workflows/`.

## Repository settings

These live in GitHub's settings, not in the repo. Re-check them after any transfer.

| Setting | Value |
|---|---|
| Pages → Source | GitHub Actions |
| Actions → General → Actions permissions | Allow isogeny-crypto, and select non-isogeny-crypto, actions: only *Allow actions created by GitHub* ticked, nothing listed. *Require actions to be pinned to a full-length commit SHA* on (the actions' own inner calls are pinned too: `upload-pages-artifact` calls `upload-artifact` by SHA, checked 2026-12-16) |
| Actions → General → Fork pull request workflows | Require approval for first-time contributors: until a contributor has had a commit or pull request merged, each of their pushes waits for a maintainer (*Reviewing a PR*, step 1) |
| Actions → General → Workflow permissions | Read repository contents and packages; *Allow GitHub Actions to create and approve pull requests* off. Each job asks for what it needs in its workflow. |
| Actions → General → Retention | 90 days (the organization's maximum) |
| General → Features | Wikis, Projects and Discussions off: the wiki is the site, and questions go in issues |
| Organization → Authentication security | Two-factor authentication required for members |
| General → Pull Requests | Squash merging only (PR title and description); auto-delete head branches |
| Ruleset for `main` *(from launch, step 13)* | Require a PR with 1 approval and the status checks `Build` and `Authorship`; block force pushes and deletion; repository admins may bypass |
| Advanced Security → Private vulnerability reporting | On: `SECURITY.md`'s reporting link uses it |
| Advanced Security → Dependency graph, Dependabot alerts | On: alerts for the pinned actions; they change nothing |
| Advanced Security → Dependabot security updates | Off until launch (step 13), then on |
| Advanced Security → Grouped security updates; Dependabot version updates | Off; version updates are switched off in `.github/dependabot.yml` |
| Advanced Security → CodeQL analysis | On, default setup: GitHub scans the Python, JavaScript and workflows, results on the *Security* tab |
| Advanced Security → Copilot Autofix | Off: maintainers write each fix themselves (*Humans are responsible*) |
| Advanced Security → Prevent direct alert dismissals | Off while there is one maintainer |
| Advanced Security → Secret Protection | Secret scanning and push protection on: a token pasted by mistake is stopped before it is public |

The workflows need no secrets.

## Writing code

Rules for the code in `site/`, the Makefile and the workflows. Checked by `make lint-code` and `make test` where a tool can; by the reviewer otherwise.

- **Plain and short.** Code explains itself; a comment gives only a reason the code can't show. Each file opens by saying what it does (checked). No history and no plan steps in the code (checked): Git keeps the history.
- **Fail plainly.** Every failure ends with a message saying what to fix, never a traceback, a hang or half a result.
- **One form for every message.** Each problem a tool reports is three lines: where (a file, or `file:line`), then `Error:` (what causes it) and `Fix:` (how to make it go away), each a sentence a newcomer can act on; `Warning:` in place of `Error:` for advice. `wiki.message` writes them, and each test checks its tool's messages with `wiki.read_messages`, which the run's Summary page and annotations read too (`github_summary.py`). Other programs' output (LaTeX, Pandoc, flake8) is quoted after our own message, not rewritten.
- **Contributors' input is untrusted.** Patterns that read it run in linear time; files have size limits; programs run with a time limit (`run_limited` in `build.py`); Pandoc reads no YAML from pages.
- **Tested.** Each fix comes with a test that fails without it, or a control that shows the test can fail.
- **Portable.** Text is read and written as UTF-8, with the encoding said (checked). Anything specific to one system is in one named place.
- **Few dependencies, each used fully.** Every package, tool and platform is justified against the goal and used to its full power, Debian packages and Python's standard library first; a job a few lines of code can do gets no tool of its own. Functions stay under a complexity of 15 (checked).

## Reviewing a PR

1. **A newcomer's checks wait for you.** Until a contributor has had a commit or pull request merged here, each push of theirs shows, in the pull request's merge box, *N workflows awaiting approval* ("This workflow requires approval from a maintainer."). Look at what changed (**Files changed**), then click **Approve workflows to run**: one click, and the checks are queued. This comes again after every push until their first merge; after it, never again for them (GitHub's warning: one harmless merged change is enough, so read every change as carefully as the first).
2. **The checks:** *Build* and *Authorship* pass. On the *Build* run's Summary page, *What to fix* is empty, and each line under *Warnings* for the changed files is dealt with, any `diff` that `verify-bib` shows for a changed `references.bib` entry included.
3. **Scope:** one scheme or one fix, touching only the page, `references.bib` and `schemes.yml`.
4. **Accuracy:** against the paper, spot-check the parameters, one step per algorithm, and each assumption (new or borrowed). Ask for section references where you can't verify something.
5. **Style:** [STYLE.md](STYLE.md), and its *Page checklist*.
6. **The `schemes.yml` line:** list, name and disc as in [CONTRIBUTING.md](CONTRIBUTING.md#home-page-lists), *Home-page lists*, and the entry's `year` right. You decide disputed discs.
7. **Build it on your computer:** `git fetch origin pull/N/head:pr-N`, `git switch pr-N`, `make preview`, then open `http://localhost:8000/`. Check each changed page in light and dark mode, and that each diagram matches the paper. Afterwards, `git switch main` and `git branch -D pr-N`.
8. **Your review:** on **Files changed**, the **+** beside a line comments on it; **Submit review** (top right) sends them all, with a choice in *Finish your review* (scroll the box to see all three):
   - **Request changes** when something must be fixed before merging: a wrong statement, a missing source. Once `main` requires an approval, the pull request can't be merged until you approve it, or someone with write access dismisses your review.
   - **Comment** for suggestions the contributor may take or leave.
   - **Approve** when it is ready.

   Write a requested change as a plain comment, **never as a suggested change**: GitHub makes the author of an applied suggestion a co-author of the commit, and *Authorship* fails. Don't push to a contributor's branch, even if they left *Allow edits by maintainers* ticked: the change stays theirs alone (CONTRIBUTING.md, *Authorship and AI*). Ask them instead.
9. **Squash and merge,** with a title that says what the change does, as a command. The commit message GitHub proposes is the pull request's title and description (*Repository settings*); check that it holds no `Co-authored-by:` line before confirming.
10. **Not taking it:** close it with a comment saying why (**Close pull request**, beside **Comment**). A pull request with unverified statements is closed with the reason; repeats go to the Code of Conduct's enforcement ladder.

## Common tasks

**Mark a scheme broken.**
1. In `schemes.yml`, add `broken: BREAKYEAR` to its line. The home-page year range and the page's banner follow from it.
2. Add the attack to *Progress*, with a link to its ePrint.
3. Add the attack to the *Progress* of dependent schemes too.

**Proceedings came out.** For entries added before their proceedings (no `doi`), run `make verify-bib ARGS='--fix KEY'`: it adds the DOI and pages, and applies Crossref's capitalization.

**Rename a page.** The filename follows the scheme's `name` in `schemes.yml`, and the home-page link follows the filename. Update both, and the links to it (`grep -rn old.md index.md schemes`); lint and the link check catch any you miss. GitHub Pages has no redirects, so the old address stops working: avoid renaming a page whose address is widely shared.

**Add a category.** Agree on it in an issue first (it changes the scope). Then add:
- `schemes/<cat>/`, and its page template `site/templates/<cat>.md`;
- a `<cat>:` list in `schemes.yml`, and `"<cat>"` in `LISTS` in `site/tools/wiki.py`;
- its sidebar title in `SECTIONS` in `site/build.py`;
- a `### <Cat>` heading and a `::: {.scheme-list list="<cat>"}` block in `index.md`;
- the category in CONTRIBUTING.md's *Scope* and *Home-page lists*, and in the *List* dropdown of *Propose a scheme* (`.github/ISSUE_TEMPLATE/propose-scheme.yml`).

**Add a technique** (a color of the discs): `TECHNIQUES` in `site/filters/discs.lua` is the one list, and says what else it needs; `make test-colors` checks them all.

**Promote a lint warning to an error.** Remove `warn=True` from the check in `site/tools/lint.py` once the existing pages comply.

## Content to check

Page subtitles must be the name's expansion as the paper writes it ([STYLE.md](STYLE.md#page-structure), *Page structure*). These were not verifiable from the abstracts; check each against its paper:

- CSI-FiSh, CSIDH, CSIDH UPKE, BIN-UE, HealSIDH, $k$-SIDH, M-SIDH, MD-SIDH, OSIDH, PIKE, POKÉ, pSIDH, SIDH, SiGamal, TOGA-UE

## Citation metadata

`CITATION.cff` names one author, the entity "Isogeny-based Cryptography Wiki contributors" (decided 2026-12-14): the wiki is cited, not individuals, and each page already credits its contributors. Its `type` is `dataset`, and `date-released` is the repository's first commit, 2026-06-01. GitHub's *Cite this repository* button reads it. Keep its `abstract` the same as the home page's subtitle.

## License

CC BY 4.0 covers everything. Contributions come in under the same license. Diagrams are redrawn in TikZ, never copied as images, and cite their source paper.

## Known issues

| Issue | Notes |
|---|---|
| Native Windows isn't supported | The diagram sandbox (`site/filters/tikz-sandbox.lua`) works on Unix paths only, and on native Windows it lets a diagram read any file (tried 2026-12-17). The build refuses to run there and says to use WSL; `make lint` works. The sandbox refuses too, should the filter be run some other way. |
| Pandoc's maths needs workarounds | Pandoc 3.1.11 (Debian 13) writes MathML that differs from LaTeX. `site/filters/maths.lua` rewrites each formula's TeX before Pandoc converts it, and `build.py` (`REWRITES`) undoes each rewrite in the TeX kept in the page. Fixed: (1) every plain `( ) [ ] \|` stretches, so only those after `\left`, `\right`, `\middle` now do; (2) `*` is the keyboard asterisk, set high, now the centered `∗` (U+2217); (3) `\tilde` is a combining tilde (U+0303), placed off-center, now the spacing tilde (U+02DC); (4) `\setminus` is a keyboard backslash, now `∖` (U+2216). Not fixed: `\hat`, `\check` and wide accents sit off-center; capital Greek is slanted. Upstream (texmath, Pandoc's maths library, checked 2026-12-15): (4) is fixed in texmath 0.13.4; (1)–(3) were not reported. In each yearly window, run `make test-maths` with the new Pandoc: a control that fails says Pandoc no longer needs that fix, so it can be removed. Then decide whether to keep, remove or report the others. |
| Pandoc links reference titles to the DOI | `site/filters/biblinks.lua` links them to the `url` field (the ePrint) instead. It would not be needed if `references.bib` kept no `doi` fields: a bibliography-policy decision. |
| dvisvgm drops colors | dvisvgm 3.4.4's `collapse-groups` optimizer, with `--no-fonts`, loses the color of text colored inside maths. `tikz.lua` leaves that module out; `site/tests/diagrams/good.md` fails if a color is lost. In each yearly window, try `--optimize` whole with the new dvisvgm. |
| The palette assumes how browsers apply the dark-mode filter | Each dark palette value is computed from `invert(0.9) hue-rotate(180deg)` in sRGB, as browsers apply CSS filter functions. If diagrams and the site's colors ever look different in dark mode, check this first. |
| Search matches words literally | A section matches when it contains every word typed, as typed (README.md, *How a build works*): no tolerance for typos and no word forms, so "isogenies" doesn't find "isogeny"; formulas are indexed as their bare symbols. The index grows by about 6 KB a page (169 KB for 27 pages in 2026), downloaded once and compressed by the host, which is fine up to a few hundred pages. The browser half (`site/js/site.js`) has no automated test, since that would need a JavaScript runtime. Check it by hand after changing it, and in each yearly window: a search finds a page and a section, Enter opens the first result, Escape clears the box, the result count is read out, and with the browser offline (DevTools → Network → Offline, then a first search after reloading) the box says "Search is unavailable". |
| Contributor credits need the GitHub API | Usernames are looked up in CI only (`make profiles`, with its token); local builds credit git names instead. Renamed pages cost one extra call per old path. |

Personal tooling (AI prompts, downloaded papers) belongs in the gitignored `papers/` directory.
