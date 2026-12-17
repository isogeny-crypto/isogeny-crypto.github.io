# Isogeny-based Cryptography Wiki

[![Build](https://github.com/isogeny-crypto/isogeny-crypto.github.io/actions/workflows/build.yml/badge.svg)](https://github.com/isogeny-crypto/isogeny-crypto.github.io/actions/workflows/build.yml)

Source for **[isogeny-crypto.github.io](https://isogeny-crypto.github.io)**. The pages are Markdown; [Pandoc](https://pandoc.org) turns them into a static website, with math as MathML and TikZ diagrams drawn by TeX as SVG. The rest is a thin layer of our own in [`site/`](site/README.md).

- **To add content:** [CONTRIBUTING.md](CONTRIBUTING.md) says how to send a change, and [STYLE.md](STYLE.md) what a page contains.
- **To maintain the wiki:** [MAINTAINING.md](MAINTAINING.md).

This file covers the build.

## Principles

The aim is information that stays available and readable for years with little upkeep. The wiki relies on tools and a host it doesn't own, so these are aims, backed by the choices it does control. The principles of the content are in [CONTRIBUTING.md](CONTRIBUTING.md#principles).

1. **Stable.**
   - The wiki is built with community-maintained free and open-source tools (Pandoc, TeX Live, Python, GNU make and Git), as packaged in Debian stable, which changes them only for security and serious bugs.
   - CI runs in a Debian image pinned by digest, and the math font and GitHub's actions are pinned exactly.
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
   - Pages work without JavaScript: math is MathML, not drawn by a script.
   - For the build: contributor input is untrusted. TeX runs sandboxed, pages can't contain raw HTML, and diagrams pass an allowlist.
   - For CI: only GitHub's own actions, pinned, with the fewest permissions and no configured secrets. Each run installs the tools from Debian's archives, its security archive included, so they come with Debian's latest security fixes.
5. **Friendly to every reader.** We try to make the wiki easy to read for everyone, and claim no more than we have checked. The steps taken so far:
   - Math is MathML, with each formula's TeX kept alongside it, and every diagram has a text description.
   - Text follows the reader's size setting, and nothing scrolls sideways on a phone except wide formulas, tables and diagrams. The links, the search, the menu and the light/dark switch are built to work from the keyboard.
   - The palette has at least 5:1 contrast, and its colors are chosen to stay distinct under the three common forms of color blindness.
   - Automated checks test part of WCAG 2.2 AA, the guideline we follow, and a manual checklist is run once a year.
   - Not there yet: screen readers don't read the math well (Narrator with Edge, tried 2026-12-17).
   - Not tried yet: NVDA, JAWS and VoiceOver, and most of the [manual checklist](MAINTAINING.md#accessibility-checklist-manual).

   If you use a screen reader or other assistive technology, please try a page and tell us in an [issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new) what works and what doesn't. Suggestions are welcome too: we work them in.

## Requirements

| Tool | Version | For |
|---|---|---|
| [Pandoc](https://pandoc.org/installing.html) | 3.1.3 or later | the pages, citations, math |
| [Python](https://www.python.org/downloads/) | 3.12 or later | the build, lint and checks (standard library only) |
| [TeX Live](https://tug.org/texlive/), not MiKTeX | 2024 or later | the diagrams |
| [GNU make](https://www.gnu.org/software/make/) | 3.81 or later | the commands below |
| [Git](https://git-scm.com/downloads) | 2.43 or later | the page credits and dates, from the history |

These are the oldest versions the wiki was tried with, not known limits, except TeX Live: until 2023, TeX Live's LuaTeX could let a TeX file run commands ([CVE-2023-32700](https://nvd.nist.gov/vuln/detail/cve-2023-32700)) and reach the network ([CVE-2023-32668](https://nvd.nist.gov/vuln/detail/cve-2023-32668)), so the wiki needs TeX Live 2024 or later. `make build` refuses an older Pandoc, Python or TeX Live.

From TeX Live, the diagrams need the programs `dvilualatex`, `dvisvgm` and `kpsewhich`, and these files:

- LaTeX: `article.cls`;
- the AMS packages: `amsmath.sty`, `amssymb.sty`;
- TikZ and its colors: `tikz.sty`, `pgfsys-dvisvgm.def`, `xcolor.sty`;
- commutative diagrams: `tikz-cd.sty`;
- Computer Modern's fonts: `cmr10.tfm`.

A full TeX Live has them all. Systems split TeX Live into packages differently, so the command for your system in *Install* may miss one. `make build` checks for each file first, and names any that is missing.

Maintainers also check the code, with the tools in `DEBIAN_PACKAGES_CODE` in the [Makefile](Makefile); contributors don't need them. On Debian: `sudo apt install black flake8 mypy bandit lua-check yamllint codespell shellcheck`.

## Install

For each system below: the commands that passed `make test`, and the versions they passed with.

### Debian

Debian 13 or later: Debian 12's Pandoc and Python are too old. `cat /etc/debian_version` shows your version; to upgrade, follow Debian's [upgrade guide](https://www.debian.org/releases/trixie/release-notes/upgrading.en.html). These are the packages CI uses (`DEBIAN_PACKAGES` in the [Makefile](Makefile)).

```bash
sudo apt update
sudo apt install git make pandoc python3 texlive-latex-base texlive-latex-recommended texlive-pictures texlive-fonts-recommended dvisvgm
```

Tried on Debian 13.5 (2026-12-17), with Pandoc 3.1.11.1, Python 3.13.5, TeX Live 2024, dvisvgm 3.4.4, make 4.4.1 and Git 2.47.3.

- **On Windows,** use Debian in WSL, which runs Linux inside Windows. Native Windows isn't supported: the build refuses to run there, because the diagram sandbox needs a Unix system. To set up WSL ([Microsoft's guide](https://learn.microsoft.com/en-us/windows/wsl/install)), run `wsl --install -d Debian` in PowerShell, open *Debian* from the Start menu, choose a user name and password, check the version as above, and run the lines above. Keep the wiki in your Linux home folder (`~`), not under `/mnt/c`, where builds are slow. On native Windows, `make lint` still works.
- **On a Chromebook,** turn on the Linux development environment ([Google's guide](https://support.google.com/chromebook/answer/9145439)), which is Debian, check its version as above, and run the lines above in its terminal. Managed school or work Chromebooks may have it switched off.
- **On Ubuntu** 26.04 or later, run the same lines. In WSL, install it with `wsl --install -d Ubuntu-26.04`. Ubuntu 24.04's TeX Live (2023) is older than the wiki accepts: upgrade Ubuntu. Tried on Ubuntu 26.04.1 (2026-12-17) with Pandoc 3.7.0.2, Python 3.14.4, TeX Live 2025, dvisvgm 3.6, make 4.4.1 and Git 2.53.0.

### Fedora

```bash
sudo dnf install git-core make pandoc-cli python3 texlive-latex texlive-amsmath texlive-amsfonts texlive-pgf texlive-tikz-cd texlive-dvisvgm texlive-dvips
```

Tried on Fedora 45 (2026-12-17), with Pandoc 3.7.0.2, Python 3.15.0, TeX Live 2026, dvisvgm 3.6, make 4.4.1 and Git 2.56.1.

### openSUSE

openSUSE's `sudo` asks for root's password.

```bash
sudo zypper install git make pandoc-cli python313 texlive-latex texlive-latex-bin texlive-amsmath texlive-amsfonts texlive-pgf texlive-tikz-cd texlive-cm texlive-dvisvgm texlive-dvips
```

Tried on openSUSE Tumbleweed 20261102 (2026-12-17), with Pandoc 3.14, Python 3.13.18, TeX Live 2026, dvisvgm 3.6, make 4.4.1 and Git 2.56.1.

### Arch Linux

The line has no `sudo` because it was tried in Arch's WSL image, which runs as `root`. Elsewhere, put `sudo` in front.

```bash
pacman -S git make pandoc-cli python texlive-basic texlive-latex texlive-latexrecommended texlive-pictures texlive-bin dvisvgm
```

Tried on Arch Linux (2026-12-17), with Pandoc 3.11, Python 3.14.10, TeX Live 2026, dvisvgm 3.7, make 4.4.1 and Git 2.56.1.

### macOS

Install [Homebrew](https://brew.sh) first. macOS's own `make` works. Tried on Apple Silicon only. There are two routes: the first saves disk space, the second is a single command.

**BasicTeX**, a small TeX Live. The lines below add the two packages it lacks, `tikz-cd` and `dvisvgm`. `path_helper` puts TeX on the PATH of this terminal; new terminals find it by themselves. `sudo` asks for your password.

```bash
brew install pandoc python git
brew install --cask basictex
eval "$(/usr/libexec/path_helper)"
sudo tlmgr update --self
sudo tlmgr install tikz-cd dvisvgm
```

**Homebrew's full TeX Live:** one command, but 2.2 GB to download and 4.6 GB installed.

```bash
brew install pandoc python git texlive dvisvgm
```

Both routes passed `make test` on 2026-12-17, on macOS 26.7.3 on GitHub's servers, not a new Mac. That Mac already had Python and Git; on a new one, macOS may first ask to install its command-line tools. They were tried with Ghostscript installed, which the wiki needed then and no longer does. Versions: Pandoc 3.14, Python 3.15.3, TeX Live 2026, dvisvgm 3.6 (BasicTeX) or 3.6.1 (Homebrew), macOS's make 3.81 and Git 2.56.1.

### Other systems

Install the tools in *Requirements* with your package manager, or from their official pages, linked there. Package names differ between systems: to find the package that holds one of the files listed in *Requirements*, search for the file, as in `dnf provides '*/tikz-cd.sty'` on Fedora, or `apt-file search tikz-cd.sty` on Debian (after `sudo apt install apt-file` and `sudo apt-file update`). [Repology](https://repology.org) lists each tool's package names and versions across systems. If you try one, tell us in an [issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new) what worked, and it can join this list.

## Quick start

To build the wiki and look at it, once the tools are installed:

```bash
git clone https://github.com/isogeny-crypto/isogeny-crypto.github.io.git
cd isogeny-crypto.github.io
make preview
```

Then open http://localhost:8000. `make test` runs everything CI checks. To contribute, start from [CONTRIBUTING.md](CONTRIBUTING.md#on-your-computer), *On your computer*, which clones your own fork instead.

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
| `PYTHON`, `PANDOC`, `LATEX`, `DVISVGM`, `KPSEWHICH`, `GIT` | `python3`, `pandoc`, `dvilualatex`, `dvisvgm`, `kpsewhich`, `git` | The tools, for one installed elsewhere or under another name |
| `OUT` | `docs` | Where the site is built |
| `PORT` | `8000` | The port of `make preview` |
| `ARGS` | (empty) | Arguments for a helper or a check |
| `MIN_PANDOC`, `MIN_PYTHON`, `MIN_TEXLIVE` | `3.1.3`, `3.12`, `2024` | The oldest versions the build accepts |
| `PAGE_TIME_LIMIT` | `60` | Seconds one page's build may take before it is stopped |
| `DEBIAN_IMAGE`, `DEBIAN_PACKAGES`, `DEBIAN_PACKAGES_CODE` | see the Makefile | CI's platform: the Debian 13 image, pinned by digest, and its packages; the workflows hold copies, which `make test` checks |
| `BLACK`, `FLAKE8`, `MYPY`, `BANDIT`, `LUACHECK`, `YAMLLINT`, `CODESPELL`, `BIOME`, `ACTIONLINT`, `ZIZMOR`, `SHELLCHECK` | the tools' names | The code checks, for one installed elsewhere |
| `BIOME_VERSION`, `ACTIONLINT_VERSION`, `ZIZMOR_VERSION` and their `_SHA256` | see the Makefile | The releases `make lint-extra` was last run with, and their hashes |
| `PAGELLA_MATH_VERSION` | `1.632` | The version of the math font shipped in `site/fonts/` |

Two environment variables are read by the tools: `GITHUB_TOKEN`, for `make profiles` (set by CI), and `BIBCHECK_MAILTO`, an email address that `make verify-bib` sends to Crossref for its faster "polite" service.

## Layout

```
index.md                  home page: introduction, legend, the scheme lists
schemes.yml               every listed scheme: name, bib key, disc, broken year
schemes/<list>/*.md       one page per scheme (key-establishment, digital-signature)
references.bib            the papers that introduce the schemes in schemes.yml
site/                     the build: template, CSS, JavaScript, filters, tools, tests (site/README.md)
.github/                  CI workflows, issue forms, pull request template
```

Generated, not committed: `docs/` (the site), `.tikz-cache/` (diagrams), `.cache/` (Crossref answers), `.github-profiles.json` (GitHub usernames for the credits).

## How a build works

`make build` runs `site/build.py`, which:

1. checks the tools, their versions, and the TeX files the diagrams need;
2. converts each page with Pandoc, `site/template.html` and the Lua filters in `site/filters/`, in this order: `maths`, `schemes`, `tikz`, `discs`, `links`, `refs` and `layout`, then citeproc and `biblinks`. Any Pandoc warning stops the build;
3. writes `search.json` (one entry per section), `sitemap.xml` and `robots.txt`;
4. copies `site/css/`, `site/js/` and `site/fonts/`.

Each page's credits and its *Modified* date come from git history. What each filter does is at the top of its file.

**Search** is the wiki's own code, with no library and no server, so it works on any static host and in every fork's preview. `search_entries()` in `site/build.py` writes `search.json` from the built pages: one entry per `##` section (page, subtitle, section, link and plain text), since every scheme page has the same sections and a reader wants the right one. The *Search* part of `site/js/site.js` downloads it at the first search, once. A section matches when it contains every word typed, ignoring case and accents ("seta" finds Séta); sections with the words in their page or section title come first, and the first 8 are shown with a snippet. Without JavaScript the search box is hidden. `make test-layout` checks the index (every page has entries, every link exists, no TeX or heading numbers in the text); the browser half has no automated test, since that would need a JavaScript runtime (MAINTAINING.md, *Known issues*).

## CI

Three workflows in `.github/workflows/`, each running in the pinned Debian container. Each file opens by saying what it does.

- `build.yml` runs `make test` on every push and pull request. The run's Summary page lists what to fix first, and each problem is also an annotation (`site/tools/github_summary.py`). A push to `main` publishes the live site; a push in a fork publishes that fork's preview on its own Pages site.
- `authorship.yml` checks that every change has one human author.
- `links.yml` checks once a month that the links leaving the wiki still work, and opens an issue if one is dead.

GitHub settings: [MAINTAINING.md](MAINTAINING.md#repository-settings).

## Troubleshooting

| Symptom | What to do |
|---|---|
| The build says a tool is missing or too old | The message names the tool and where to get it. If it is installed under another name or path, tell make: `make LATEX=/path/to/dvilualatex build`. |
| A lint error | The message names the file, the rule, and the section of the guide to read. For `references.bib` layout: `make format`. |
| A diagram fails | The message names the page, the diagram and the TeX error, with the line it points at. |
| TeX Live ignores a setting of yours, such as `TEXINPUTS` | LaTeX and dvisvgm get only the environment variables listed in `TOOL_ENVIRONMENT` (`site/build.py`): the path, home folder, locale, temporary folder, library paths, `LATEX`, `DVISVGM` and the `TEXMF…` variables. Everything else, such as a token, is withheld, so that a diagram can't read it. Put your files in a tree that a `TEXMF…` variable names instead, such as `TEXMFHOME` (`kpsewhich -var-value TEXMFHOME` shows where it is). |
| The link check fails | The message names the page and the link. Usually a heading was renamed. |
| Search says it is unavailable | Open the site through `make preview`, not from the files: browsers don't let a page opened from disk load `search.json`. |

## License and citation

Everything here is licensed under **[CC BY 4.0](LICENSE)**. You may reuse or fork it with credit, for example:

> Based on the [Isogeny-based Cryptography Wiki](https://isogeny-crypto.github.io), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes were made.

To cite it, use [CITATION.cff](CITATION.cff) (GitHub's *Cite this repository* button).
