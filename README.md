# Isogeny-based Cryptography Wiki

[![Build](https://github.com/isogeny-crypto/isogeny-crypto.github.io/actions/workflows/build.yml/badge.svg)](https://github.com/isogeny-crypto/isogeny-crypto.github.io/actions/workflows/build.yml)

Source for **[isogeny-crypto.github.io](https://isogeny-crypto.github.io)**. The pages are Markdown; [Pandoc](https://pandoc.org) turns them into a static website, with maths as MathML and TikZ diagrams drawn by TeX as SVG. The rest is a thin layer of our own in [`site/`](site/README.md).

**Adding content:** [CONTRIBUTING.md](CONTRIBUTING.md), and [STYLE.md](STYLE.md) for what a page contains. **Maintaining:** [MAINTAINING.md](MAINTAINING.md). This file covers the build.

## Principles

The aim is information that stays available and readable for years with little upkeep. The wiki relies on tools and a host it doesn't own, so these are aims, backed by the choices it does control. The principles of the content are in [CONTRIBUTING.md](CONTRIBUTING.md#principles).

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
   - For CI: only GitHub's own actions, pinned, with the fewest permissions and no configured secrets. Each run installs the tools from Debian's archives, its security archive included, so they come with Debian's latest security fixes.
5. **Friendly to every reader.** We try to make the wiki easy to read for everyone, and claim no more than we have checked. The steps taken so far:
   - Maths is MathML, with each formula's TeX kept alongside it, and every diagram has a text description.
   - Text follows the reader's size setting, and nothing scrolls sideways on a phone except wide formulas, tables and diagrams. The links, the search, the menu and the light/dark switch are built to work from the keyboard.
   - The palette has at least 5:1 contrast, and its colors are chosen to stay distinct under the three common forms of color blindness.
   - Automated checks test part of WCAG 2.2 AA, the guideline we follow, and a manual checklist is run once a year.
   - Not there yet: screen readers don't read the maths well (Narrator with Edge, tried 2026-12-17).
   - Not tried yet: NVDA, JAWS and VoiceOver, and most of the [manual checklist](MAINTAINING.md#accessibility-checklist-manual).

   If you use a screen reader or other assistive technology, please try a page and tell us in an [issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new) what works and what doesn't. Suggestions are welcome too: we work them in.

## Requirements

| Tool | Version | For | On each system |
|---|---|---|---|
| [Pandoc](https://pandoc.org/installing.html) | 3.1.11 or later | the pages, citations, maths | [Repology](https://repology.org/project/pandoc/versions) |
| [Python](https://www.python.org/downloads/) | 3.12 or later, standard library only | the build, lint and checks | [Repology](https://repology.org/project/python/versions) |
| [TeX Live](https://tug.org/texlive/), with LuaTeX and dvisvgm | 2022 or later (not MiKTeX) | diagrams, drawn by `dvilualatex`: see *What TeX Live must hold* | [Repology](https://repology.org/project/texlive/versions), [dvisvgm](https://repology.org/project/dvisvgm/versions) |
| [GNU make](https://www.gnu.org/software/make/) | 3.81 or later | the commands below | [Repology](https://repology.org/project/make/versions) |
| [Git](https://git-scm.com/downloads) | any | the page credits and dates come from the history | [Repology](https://repology.org/project/git/versions) |

**What TeX Live must hold.** Package names differ between systems; these files don't. Diagrams need:

- the programs `dvilualatex` (LuaTeX with its LaTeX format) and `dvisvgm`;
- `article.cls`; `amsmath.sty`; `amssymb.sty` (the AMS fonts); `tikz.sty` and `pgfsys-dvisvgm.def` (PGF); `tikz-cd.sty`; and Computer Modern's fonts in the OT1 encoding (`cmr10.tfm`);
- dvips's PostScript headers, which dvisvgm reads for TikZ's drawing: `tex.pro`, `texps.pro`, `special.pro` and `color.pro`.

To find which package holds a file, ask your package manager. Fedora's command was tried on Fedora 45 (2026-12-17); the others are each manager's own, untested here:

| System | Which package holds `tikz-cd.sty`? |
|---|---|
| Debian, Ubuntu | `apt-file search tikz-cd.sty` (after `sudo apt install apt-file` and `sudo apt-file update`) |
| Fedora | `dnf provides '*/tikz-cd.sty'` |
| openSUSE | `zypper search --provides 'tex(tikz-cd.sty)'` |
| Arch | `pacman -F tikz-cd.sty` (after `sudo pacman -Fy`) |

A search may also find a file of the same name in a package that isn't TeX's (`color.pro` is in `a2ps` too): take the TeX one. Installing all of TeX Live always works, at a few gigabytes.

[Repology](https://repology.org) lists each tool's package name and version in each system's package repositories, so you can see whether yours is new enough. It doesn't cover winget, Windows' package manager (see *Install*).

The reference platform is Debian 13: CI builds with exactly the packages in `DEBIAN_PACKAGES` in the [Makefile](Makefile).

Maintainers also check the code, with the tools in `DEBIAN_PACKAGES_CODE` (black, flake8, mypy, bandit, luacheck, yamllint, codespell); contributors don't need them. On Debian: `sudo apt install black flake8 mypy bandit lua-check yamllint codespell shellcheck`.

## Install

**Debian 13** (the tested route):

```bash
sudo apt update
sudo apt install git make pandoc python3 texlive-latex-base texlive-latex-recommended texlive-pictures texlive-fonts-recommended dvisvgm
```

These are the packages in `DEBIAN_PACKAGES`, the ones CI uses. `cat /etc/debian_version` shows your version: 13 or a 13.x number. On Debian 12, upgrade first, as Debian's [upgrade guide](https://www.debian.org/releases/trixie/release-notes/upgrading.en.html) explains.

**Windows:** use Debian in WSL, Windows' own Linux. In PowerShell, run `wsl --install -d Debian`, open *Debian* from the Start menu, choose a user name and password, and run the two lines above. Keep the wiki in your Linux home folder (`~`), not under `/mnt/c`, where builds are slow. [Microsoft's guide to WSL](https://learn.microsoft.com/en-us/windows/wsl/install).

**Chromebook:** turn on the Linux development environment ([Google's guide](https://support.google.com/chromebook/answer/9145439)), which is Debian, and run the two lines above in its terminal, after checking its version as above. Managed school or work Chromebooks may have it switched off.

**Other systems:** not tested. Install each tool in *Requirements* with your system's package manager: find the package's name in the manager's own package search below, and check its version against *Requirements* (Repology shows the versions too). Package names differ between systems, and a system may split a tool into several packages; TeX Live in particular needs the packages that hold `amsmath`, `amssymb`, `tikz`, `tikz-cd` and dvisvgm. Where your manager lacks a tool, or has one too old, install it from its official page, linked in *Requirements*. TeX Live, not MiKTeX.

| Package manager | Systems | Its package search |
|---|---|---|
| apt | Debian, Ubuntu, ChromeOS, WSL (the Debian lines above) | [packages.debian.org](https://packages.debian.org/), [packages.ubuntu.com](https://packages.ubuntu.com/) |
| dnf | Fedora | [packages.fedoraproject.org](https://packages.fedoraproject.org/) |
| zypper | openSUSE | [software.opensuse.org](https://software.opensuse.org/) |
| pacman | Arch | [archlinux.org/packages](https://archlinux.org/packages/) |
| brew | macOS | [formulae.brew.sh](https://formulae.brew.sh/); for TeX, [MacTeX](https://tug.org/mactex/) |
| winget | Windows (native; WSL is the tested route) | `winget search NAME` in a terminal, or Microsoft's list, [winget-pkgs](https://github.com/microsoft/winget-pkgs); winget has no TeX Live package: TeX Live's [Windows installer](https://tug.org/texlive/windows.html) |

## Quick start

To build the wiki and look at it, with the tools installed:

```bash
git clone https://github.com/YOUR-USERNAME/isogeny-crypto.github.io.git
cd isogeny-crypto.github.io
make preview
```

`YOUR-USERNAME` is your GitHub account, once you have made your fork. Then open http://localhost:8000. `make test` runs everything CI checks: run it before pushing. To contribute, follow [CONTRIBUTING.md](CONTRIBUTING.md#on-your-computer), *On your computer*, from the start.

## Commands

| Command | Does |
|---|---|
| `make` or `make build` | Build the site into `docs/` |
| `make preview` | Build, then serve it at http://localhost:8000 (Ctrl+C stops) |
| `make lint` | Check the sources: pages, `schemes.yml`, `references.bib`, and every file for hidden characters. No build needed. |
| `make test` | Everything CI checks, in the same order |
| `make clean` | Delete `docs/` and the diagram cache |
| `make lint-code` | For maintainers, and run by CI: check the code's layout, errors, types, security and spelling (`DEBIAN_PACKAGES_CODE`) |
| `make format-code` | Rewrite the Python in its standard layout (black) |
| `make lint-extra` | For maintainers: check `site.js`, `style.css` and the workflows with Biome, actionlint and zizmor, which Debian doesn't package (versions and hashes in the Makefile; not run by CI) |
| `make add-scheme ARGS='…'` | Add a scheme: its `references.bib` entry and `schemes.yml` line |
| `make new-page ARGS='"NAME"'` | Start a scheme's page from its template |
| `make format` | Rewrite `references.bib` in its canonical layout |
| `make verify-bib` | Compare `references.bib` with Crossref (needs the internet) |

Every target, each check included, is listed at the top of the [Makefile](Makefile). The helpers explain their arguments at the top of their file in [`site/tools/`](site/tools/).

## Variables

Set any of them on the command line, for example `make PYTHON=py lint` or `make PORT=8080 preview`.

| Variable | Default | What it is |
|---|---|---|
| `PYTHON`, `PANDOC`, `LATEX`, `DVISVGM`, `GIT` | `python3`, `pandoc`, `dvilualatex`, `dvisvgm`, `git` | The tools, for one installed elsewhere or under another name |
| `OUT` | `docs` | Where the site is built |
| `PORT` | `8000` | The port of `make preview` |
| `ARGS` | (empty) | Arguments for a helper or a check |
| `MIN_PANDOC`, `MIN_PYTHON`, `MIN_TEXLIVE` | `3.1.11`, `3.12`, `2022` | The oldest versions the build accepts |
| `PAGE_TIME_LIMIT` | `60` | Seconds one page's build may take before it is stopped |
| `DEBIAN_IMAGE`, `DEBIAN_PACKAGES`, `DEBIAN_PACKAGES_CODE` | see the Makefile | CI's platform: the Debian 13 image, pinned by digest, and its packages; the workflows hold copies, which `make test` checks |
| `BLACK`, `FLAKE8`, `MYPY`, `BANDIT`, `LUACHECK`, `YAMLLINT`, `CODESPELL`, `BIOME`, `ACTIONLINT`, `ZIZMOR`, `SHELLCHECK` | the tools' names | The code checks, for one installed elsewhere |
| `BIOME_VERSION`, `ACTIONLINT_VERSION`, `ZIZMOR_VERSION` and their `_SHA256` | see the Makefile | The releases `make lint-extra` was last run with, and their hashes |
| `PAGELLA_MATH_VERSION` | `1.632` | The version of the maths font shipped in `site/fonts/` |

Two environment variables are read by the tools: `GITHUB_TOKEN`, for `make profiles` (set by CI), and `BIBCHECK_MAILTO`, an email address that `make verify-bib` sends to Crossref for its faster "polite" service.

## Layout

```
index.md                  home page: introduction, legend, the scheme lists
schemes.yml               every listed scheme: name, bib key, disc, broken year
schemes/<list>/*.md       one page per scheme (key-establishment, digital-signature)
references.bib            the papers that introduce the schemes in schemes.yml
site/                     the build: template, CSS, JavaScript, filters, tools, tests (site/README.md)
.github/                  CI workflows, issue forms, PR template
```

Generated, not committed: `docs/` (the site), `.tikz-cache/` (diagrams), `.cache/` (Crossref answers), `.github-profiles.json` (GitHub usernames for the credits).

## How a build works

```
make build → site/build.py
├─ check the tools and their versions
├─ each page: pandoc with site/template.html and the Lua filters in site/filters/
│    maths → schemes → tikz → discs → links → refs → layout, then citeproc and biblinks
├─ any Pandoc warning stops the build
├─ search.json (one entry per section), sitemap.xml, robots.txt
└─ copy site/css/, site/js/ and site/fonts/
```

Each page's credits and its *Modified* date come from git history. What each filter does is at the top of its file.

**Search** is the wiki's own code, with no library and no server, so it works on any static host and in every fork's preview. `search_entries()` in `site/build.py` writes `search.json` from the built pages: one entry per `##` section (page, subtitle, section, link and plain text), since every scheme page has the same sections and a reader wants the right one. The *Search* part of `site/js/site.js` downloads it at the first search, once. A section matches when it contains every word typed, ignoring case and accents ("seta" finds Séta); sections with the words in their page or section title come first, and the first 8 are shown with a snippet. Without JavaScript the search box is hidden. `make test-layout` checks the index (every page has entries, every link exists, no TeX or heading numbers in the text); the browser half has no automated test, since that would need a JavaScript runtime (MAINTAINING.md, *Known issues*).

## CI

Three workflows in `.github/workflows/`, each running in the pinned Debian container. Each file opens by saying what it does.

- `build.yml`: on every push and pull request, `make test`, with the result on the run's Summary page (what to fix first, each problem also an annotation: `site/tools/github_summary.py`); publishes `main` to the live site, and every push in a fork to that fork's Pages site, its preview.
- `authorship.yml`: every change has one human author.
- `links.yml`: once a month, opens an issue if a link that leaves the wiki is dead.

GitHub settings: [MAINTAINING.md](MAINTAINING.md#repository-settings).

## Troubleshooting

| Symptom | What to do |
|---|---|
| The build says a tool is missing or too old | The message names the tool and where to get it. If it is installed under another name or path, tell make: `make LATEX=/path/to/dvilualatex build`. |
| A lint error | The message names the file, the rule, and the section of the guide to read. For `references.bib` layout: `make format`. |
| A diagram fails | The message names the page, the diagram and the TeX error, with the line it points at. |
| The link check fails | The message names the page and the link. Usually a heading was renamed. |
| Search says it is unavailable | Open the site through `make preview`, not from the files: browsers don't let a page opened from disk load `search.json`. |

## License and citation

Everything here is licensed under **[CC BY 4.0](LICENSE)**. You may reuse or fork it with credit, for example:

> Based on the [Isogeny-based Cryptography Wiki](https://isogeny-crypto.github.io), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes were made.

To cite it, use [CITATION.cff](CITATION.cff) (GitHub's *Cite this repository* button).
