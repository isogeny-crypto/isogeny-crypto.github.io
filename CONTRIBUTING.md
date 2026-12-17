# Contributing

See also: [README.md](README.md) (build), [MAINTAINING.md](MAINTAINING.md) (maintainers), [Code of Conduct](CODE_OF_CONDUCT.md).

- [1. Ways to contribute](#1-ways-to-contribute)
  - [In the browser](#in-the-browser)
- [2. Scope](#2-scope)
- [On your computer](#on-your-computer)
- [6. Rules](#6-rules)
- [7. Commits and pull requests](#7-commits-and-pull-requests)
- [8. Checklist](#8-checklist)

## Principles

What the wiki's content stands for. The rules below put them into practice; [README.md](README.md#principles) has the principles of the system that builds the site.

1. **Open to humans.** Humans interested in isogeny-based cryptography are welcome to contribute, with or without AI assistance. A free GitHub account is needed to contribute.
2. **Humans are responsible.** Each contributor checks what they write and takes responsibility for it. Contributors' changes go through a pull request, reviewed by a maintainer before it's merged. Neither can catch everything, so readers are asked to report errors.
3. **One paper per scheme.** A scheme is listed once its paper is published at a conference or in a journal: a baseline that screens out unsound proposals, not a proof that the paper is right. Everything on a page except *Progress* comes from that paper, which the page cites. *Progress* records what came later (attacks, fixes, errata, implementations), each with a link to its source.
4. **Linked and compared.** Pages link to the other schemes they build on, differ from or break, and compare with them, so a reader can move through the field as in any wiki. A page links to the other scheme's page rather than citing its paper.
5. **Useful before complete.** What is written has been checked by its contributor; what isn't written yet says `TODO`.
6. **A faithful record.** Broken schemes stay, marked by a banner; attacks are recorded in *Progress*.
7. **Written to be understood.** Clear, correct prose. Diagrams in TikZ, each with a text description, using the shared palette, with color never the only difference.
8. **Free to reuse.** CC BY 4.0. Cite the wiki; each page credits its contributors from the git history.

## 1. Ways to contribute

| Goal | How |
|---|---|
| Report an error | **Report an issue** link on the page, or [open an issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new/choose) |
| Fix an error, improve a page, add a *Progress* entry | **Edit this page** link on the page, as in [In the browser](#in-the-browser), or on your own computer |
| Suggest a missing scheme | *Propose a scheme* issue |
| Write a page or a whole section | [On your computer](#on-your-computer), as in [Adding a scheme](#adding-a-scheme). It helps to [open an issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new) first saying what you plan, so no one else starts the same work |

To see what others are working on, look at the [open issues](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues) and [pull requests](https://github.com/isogeny-crypto/isogeny-crypto.github.io/pulls).

There are two ways to work; use whichever you're comfortable with:

- **On your own computer:** a one-time install of Pandoc, TeX and a few other tools ([README.md](README.md#install)). Then a preview takes seconds. This is the way to write a page or a whole section, and the way maintainers review. The tools are tested on Debian; other systems should work but aren't checked.
- **In the browser:** nothing to install, for small changes, such as fixing an error or adding a *Progress* entry. If you set up a preview, it takes about 3 minutes to update after each change.

## In the browser

Small changes, such as fixing an error or adding a *Progress* entry, can be made in a web browser, with nothing to install. For a new page or a whole section, work on your own computer: in the browser, each preview takes minutes. You change your own copy of the wiki on GitHub (your *fork*), check the result on your own preview site if you set one up, and then ask for the change to be taken into the wiki (a *pull request*). A maintainer reviews it and merges it. [GitHub's glossary](https://docs.github.com/en/get-started/learning-about-github/github-glossary) explains GitHub's words.

### One-time setup

Optional. It gives you your own preview site, where you see your change as the wiki will show it, maths and diagrams included, before you send it. It takes six steps, once. Without it you can still make changes: the pull request's checks say whether your change builds, but you don't see it. To skip it, sign in to GitHub and go to *Fix something or add a Progress entry*.

1. Sign in to [GitHub](https://github.com/), or create a free account.
2. Open the [wiki's repository](https://github.com/isogeny-crypto/isogeny-crypto.github.io) and click **Fork** (top right). On the next page, click **Create fork** (bottom right), leaving everything as it is. Your fork is at `https://github.com/YOUR-USERNAME/isogeny-crypto.github.io`.
3. Click the **Actions** tab, then the green button **I understand my workflows, go ahead and enable them**. This lets your fork build the site.
4. Click the **Settings** tab, then **Pages** in the list on the left. Under *Source*, click **Deploy from a branch** and choose **GitHub Actions**. It saves by itself. Leave the rest of the page alone: the wiki has its own workflow, so don't click **Configure**.
5. Build your preview once: click the **Actions** tab, then **Build** in the list on the left. Click **Run workflow** (top right), then **Run workflow** again in the box that opens. The run appears in the list (reload the page if it doesn't) and takes about 3 minutes. When it shows a green tick, your preview is at `https://YOUR-USERNAME.github.io/isogeny-crypto.github.io/`.
6. Click the **Settings** tab, then **Environments** in the list on the left, then **github-pages**. Scroll down to *Deployment branches and tags*, click **Selected branches and tags** (on its right) and choose **No restriction**. It saves by itself. This lets your preview show your changes.

### Fix something or add a Progress entry

1. On the wiki, open the page and click **Edit this page**. GitHub opens the file in its editor and says that your change will go to a new branch in your fork. That is what should happen. If GitHub says you need to fork the repository first, click **Fork this repository**: it makes your fork and opens the editor.

   If you have write access to the wiki's repository (maintainers do), GitHub would change the wiki itself instead. Open the file in your fork: in the editor's address, replace `isogeny-crypto/isogeny-crypto.github.io` with `YOUR-USERNAME/isogeny-crypto.github.io`.
2. Make the change. A *Progress* entry is a bullet under `## Progress`, near the end of the file, written as in [§6.6](#66-progress-sections); leave any `TODO` lines there that still apply. The **Preview** tab shows the text roughly; the maths and the diagrams appear only on your preview site.
3. Click **Commit changes...** (top right). Replace the message with a short one saying what the change does, such as `Fix degree of phi in QFESTA keygen`. If GitHub offers a choice, choose **Create a new branch for this commit and start a pull request**. Click **Propose changes**. GitHub saves the change on a new branch in your fork, named like `patch-1` (any name works), and shows a page called *Comparing changes*. Don't click **Create pull request** there yet. If you did *One-time setup*, check your preview first; if not, go to *Open a pull request*.
4. To change another file as part of the same change, open your fork, choose your branch (such as `patch-1`) in the branch menu at the top left, open the file, click the pencil (**Edit**), and commit to that branch. To add a file, click **Add file** on your branch, then **Create new file**.

### Check your preview

Only if you did *One-time setup*.

1. Each change starts a build in your fork. Open your fork's **Actions** tab and the newest **Build** run: a turning circle means it is running, a green tick that it passed and your preview is updated, a red cross that a check failed.
2. If it failed, click the run and scroll down to *What to fix*. Each problem there says where it is (the file, and the line), the **Error** (what causes it) and the **Fix** (how to make it go away). The same problems are listed again at the bottom, under *Annotations*. Make the fix on the same branch, and a new build starts.
3. When it passes, open your preview, `https://YOUR-USERNAME.github.io/isogeny-crypto.github.io/` (reload if it shows the old page), and check your change in light and dark mode. Your preview shows the branch that built last: after a change on another branch, it shows that one. To see this branch again, open its newest **Build** run and click **Re-run all jobs**.

If something goes wrong:

- **No Build run appears** in the **Actions** tab: Actions are off in your fork. Do step 3 of *One-time setup*.
- **Build passes but Deploy fails** with *Branch "YOUR-BRANCH" is not allowed to deploy to github-pages due to environment protection rules* (under *Annotations*, at the bottom of the run's page): do step 6 of *One-time setup*, then click **Re-run all jobs** (top right of the run's page).
- **Deploy fails for another reason:** the run's Summary says what to check.

### Open a pull request

1. Open your fork's main page and choose your branch in the branch menu (top left). Click **Contribute**, then **Open pull request**. Check the row at the top: it reads *base repository: isogeny-crypto/isogeny-crypto.github.io* and *base: main*, then your fork and your branch. On your first pull request, a box on the right welcomes you and may cover the end of the row: close it with its **X**.
2. **Title:** GitHub suggests your commit message, or your branch's name, such as *Patch 1*, if the branch has several commits. Make it say what the change does, as your commit message did.
3. **Description:** GitHub fills it in from a form. Write the **Change** in a sentence and the **Source** (the paper, such as `ePrint 2024/760`). Tick a box by writing `[x]` in place of `[ ]`, and only when it is true. When the pull request is merged, the title and description become the change's record in the wiki's history.
4. Click **Create pull request**. Two checks run: **Build**, as in your fork, and **Authorship**, which checks that the change is yours. It fails on a `Co-authored-by:` line or a "Generated with" line in a commit message, the title or the description (see [AI tools](#610-ai-tools)). Until you have had a pull request merged, the checks wait for a maintainer to let them run, each time you push: at first no checks show, or *Some checks need approval*, and **Merge status** (top right) has a red mark. They run once a maintainer approves them. Three things on the page are normal: *This branch has not been deployed*, and the check *Deploy* shown as skipped, since a pull request isn't published until it is merged; and *Merge is blocked: User does not have push access to the repository.*, since only maintainers merge.

### Review and merge

- A maintainer reads the change against the paper, builds it on their own computer to see the pages, and may comment or ask for changes. Your preview is for you: the review doesn't need it. Make them on the same branch, as in step 4 of *Fix something or add a Progress entry*, or step 6 of *Make a change* on your computer: the pull request and your preview update by themselves. Reply to each comment, so the maintainer knows it's done.
- When it's ready, the maintainer merges it (squashed into one change), and it appears on the wiki a few minutes later. GitHub then offers to delete your branch: do.
- If you're stuck, say so in a comment on the pull request, or [open an issue](https://github.com/isogeny-crypto/isogeny-crypto.github.io/issues/new). An unfinished pull request is fine.

### Before your next change

Bring your fork up to date: on its main page, click **Sync fork**, then **Update branch**. Then start again at *Fix something or add a Progress entry*.

## 2. Scope

The wiki covers isogeny-based **key establishment** (key exchange, PKE, KEM, updatable encryption, PAKE, …) and **signature** schemes (including identification protocols and ring, threshold, blind, adaptor, and designated-verifier signatures). A scheme qualifies if it is:

1. **Peer-reviewed:** published at a conference or in a journal. An ePrint alone doesn't qualify.
2. **Named** by its paper. A scheme its paper doesn't name is listed by its authors' initials, as the literature cites it (JS, GPS, BDKLP).
3. **New or modified:** named variants count (e.g. AprèsSQI). Attacks, implementations and fixes don't; they go in the scheme's [*Progress*](#66-progress-sections) section.

Each scheme gets one page. When one paper introduces several schemes, each gets its own page, and they share one BibTeX entry. For other primitives (hash functions, VDFs, …), open an issue first.

## On your computer

The main way to contribute, and the way to write a page or a whole section. You install the tools once; after that you work in your own editor, and a preview of the whole wiki takes seconds. Commands are typed in a terminal. The tools are tested on Debian; other systems should work but aren't checked. For Git itself, Software Carpentry's [Version Control with Git](https://swcarpentry.github.io/git-novice/) and GitHub's [Git Guides](https://github.com/git-guides) are good introductions.

### One-time setup

1. Install the tools: [README.md](README.md#install), *Install*.
2. Tell Git who you are. The name and email you give here go into each change you make, and **both are public**: anyone can read them in the wiki's history. The wiki credits you from them.
   - **Name:** your real name, or your GitHub username.
   - **Email:** one your GitHub account has, so that the credits link to your GitHub profile. To keep your own address private, use the `@users.noreply.github.com` address that GitHub gives you: on GitHub, click your picture, then **Settings**, then **Emails**. It is in the text at the top of the page, which says that web-based Git operations are linked to it.
   ```bash
   git config --global user.name "YOUR-NAME"
   git config --global user.email "YOUR-PUBLIC-EMAIL"
   ```
3. Connect Git to your GitHub account, so that you can send your changes to GitHub (*push* them). If Git already pushes to GitHub from this computer, skip this step. Otherwise, the steps below set up an *SSH key*: a pair of files on your computer, whose public half you give to GitHub, which then recognizes your computer. Nothing else needs installing. (Other ways work too, as [GitHub's guide](https://docs.github.com/en/get-started/git-basics/about-remote-repositories) explains; then clone with the address they use in step 5.)
   1. Make the key, labeled with the email you log in to GitHub with, as GitHub's own guide does. The label only names the key, so you can tell your keys apart; GitHub recognizes you by the key itself.
      ```bash
      ssh-keygen -t ed25519 -C "YOUR-LOGIN-EMAIL"
      ```
      Press Enter to keep the file it suggests. It then asks for a passphrase, which protects the key if someone copies your files: type one (nothing shows as you type), and Git asks for it when you push; or press Enter twice for none.
   2. Show the public half, and copy the line it prints, from `ssh-ed25519` to your email:
      ```bash
      cat ~/.ssh/id_ed25519.pub
      ```
   3. On GitHub, click your picture (top right), then **Settings**, then **SSH and GPG keys** in the list on the left, then **New SSH key**. Give it a title that names this computer, paste the line into *Key*, and click **Add SSH key**.
   4. Check that GitHub recognizes it:
      ```bash
      ssh -T git@github.com
      ```
      The first time, it asks whether to trust GitHub's server and shows its fingerprint: check that it is one of [GitHub's fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints), then type `yes`. If you chose a passphrase, it asks for it. It should end by greeting you by your GitHub username: *Hi YOUR-USERNAME! You've successfully authenticated, but GitHub does not provide shell access.*

   [GitHub's guide to SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh) says more.
4. Make your own copy of the wiki on GitHub (your *fork*): open the [wiki's repository](https://github.com/isogeny-crypto/isogeny-crypto.github.io) and click **Fork** (top right). On the next page, click **Create fork** (bottom right), leaving everything as it is.
5. Copy your fork to your computer (*clone* it), and tell Git where the wiki itself is (`upstream`), so that you can bring in others' changes:
   ```bash
   git clone git@github.com:YOUR-USERNAME/isogeny-crypto.github.io.git
   cd isogeny-crypto.github.io
   git remote add upstream https://github.com/isogeny-crypto/isogeny-crypto.github.io.git
   ```
6. Build the wiki and look at it:
   ```bash
   make preview
   ```
   Then open http://localhost:8000/ in your browser (on Windows, any browser opens it from WSL). The first build draws every diagram, which takes longer; later builds draw only the diagrams that changed. Press Ctrl+C in the terminal to stop it.

### Make a change

1. Start from the wiki as it is now, on a new *branch* (a named line of changes, kept apart from `main`):
   ```bash
   git switch main
   git pull upstream main
   git push origin main
   git switch -c fix-qfesta-keygen
   ```
   Any branch name works; `fix-…`, `progress-…` or `add-…` say what it's for. The first three lines bring your copy and your fork up to date, so the checks compare your change with the wiki as it is now.
2. Edit the files in any text editor. To see the result, run `make preview` again (Ctrl+C stops the last one) and reload the page. `make lint` checks the rules in a second, without building.
3. Before you send it, run `make test`: it does everything the checks on GitHub do, and prints a line for each. If all is well, its last line is *make test passed.* If not, it stops at the first check that fails. Each problem it finds says where it is (the file, and the line), the **Error** (what causes it) and the **Fix** (how to make it go away).
4. Save the change in Git (*commit* it), naming each file you changed or added:
   ```bash
   git add schemes/key-establishment/qfesta.md
   git commit -m "Fix degree of phi in QFESTA keygen"
   ```
   The message says what the change does, as in [§7](#7-commits-and-pull-requests). `git status` lists what you changed.
5. Send it to your fork:
   ```bash
   git push -u origin fix-qfesta-keygen
   ```
   Git prints a link that starts `https://github.com/YOUR-USERNAME/isogeny-crypto.github.io/pull/new/`. Open it: GitHub shows the pull request form. Check the row at the top, as step 1 of [Open a pull request](#open-a-pull-request) says, then go on from its step 2.
6. After a review, or to add more: change the files on the same branch, then `make test`, `git add`, `git commit` and `git push` again (without `-u origin …` from now on). The pull request updates by itself; its checks may wait for a maintainer again, as in step 4 of [Open a pull request](#open-a-pull-request).

### Adding a scheme

The tools do the bookkeeping, so you can spend your time on the content. Work on a new branch, as in step 1 of *Make a change*.

1. **Paper:** work from the paper that introduces the scheme (the proceedings version, or the latest ePrint revision).
2. **List it**, if the home page doesn't already: one command writes its `references.bib` entry (from Crossref, or from the ePrint if the proceedings aren't out) and its `schemes.yml` line.
   ```bash
   make add-scheme ARGS='YYYY/NNNN "NAME" --list LIST --disc "DISC"'
   ```
   In place of the capitals:
   - `YYYY/NNNN`: the paper's ePrint number, such as `2024/760`, or the DOI of its published version.
   - `NAME`: the scheme's name, exactly as the paper writes it, in double quotes.
   - `LIST`: `key-establishment` or `digital-signature`.
   - `DISC`: its share of each technique, such as `torsion=50 quaternion=50`, chosen as in [§6.7](#67-home-page-lists).

   If the proceedings aren't out yet, it says so and asks you to add `--venue` and `--year`, such as `--venue ASIACRYPT --year 2026`. Add `--dry-run` at the end, inside the quotes, to see the result without writing it. Then check the entry against the paper. The home page lists the scheme by its year, wherever its line is.
3. **Page:** start it from the template, with the title, today's date and the citation key filled in. For example, for Updatable FESTA, which is listed already:
   ```bash
   make new-page ARGS='"Updatable FESTA"'
   ```
   This writes `schemes/key-establishment/updatablefesta.md`. A name with spaces needs the double quotes inside the single ones. Each section starts as a `TODO` line saying what to write. Write at least the subtitle and the Overview, following [§6](#6-rules); a section you don't write keeps its `TODO`. `make preview` shows the page as you write, and the home page links to it by itself. The page is published once its pull request is merged.
4. **Send it:** steps 3 to 5 of *Make a change*. Add the page, and `references.bib` and `schemes.yml` if step 2 changed them.

### Before your next change

Once your pull request is merged or closed, delete its branch, and start the next change at step 1 of *Make a change*:

```bash
git switch main
git branch -D fix-qfesta-keygen
git push origin --delete fix-qfesta-keygen
```

The last line deletes the branch in your fork; skip it if GitHub already did.

## 6. Rules

### 6.1 Page structure

These `##` sections, in this order:

| Section | Content |
|---|---|
| **Overview** | **One paragraph**, plain English: the problem, what the scheme builds on, and its key idea. Cites the introducing paper. |
| **Scheme Design** | The algorithms in the paper's order and with its names, as `###` subsections. Key establishment: parameters → keygen → encrypt/encapsulate → decrypt/decapsulate. Signatures: parameters → keygen → identification protocol → sign → verify, naming the transform used (Fiat–Shamir, …). |
| **Security Assumptions** | Theory only: the security notion proved (e.g. IND-CPA, sEUF-CMA in the QROM), then one bullet per hardness assumption with its **name**, a precise statement, and whether it is **new** or **borrowed**. A borrowed assumption links to the wiki page of the scheme that introduced it (`…/<scheme>.qmd#security-assumptions`). If that scheme has no page yet, create a draft for it ([Adding a scheme](#adding-a-scheme), step 3) and link that. No attack costs, parameter conditions, or implementation remarks: attacks belong in *Progress*, and parameter conditions in *Scheme Design*. |
| **Progress** | As in [§6.6](#66-progress-sections). `TODO` is acceptable. |

- **`TODO`** marks what is still to come: a paragraph `TODO`, or `TODO: …` saying what to write or where to look (`TODO: ePrint 2019/1288.`). It may stand alone in a section not yet written, or beside written paragraphs in any section. No section is left empty: write it, or write `TODO`. The Overview is the one section that must be written.

- **Frontmatter:** `title` is the name exactly as the paper writes it. `subtitle` is the name's expansion as the paper writes it (e.g. `binary SIDH`). `date` is the date the page was created (`YYYY-MM-DD`).
- **Broken schemes:** don't add a banner. A page whose `schemes.yml` line has `broken: YEAR` gets *Broken in YEAR: see Progress.* above its Overview automatically.
- **Don't add** `#` headings, hand-numbered headings, or a *References* section; all three are generated.

### 6.2 Writing

- Write for researchers. Every claim must be **traceable to a cited paper**. Never guess; leave the point out or write `TODO`.
- **Define every symbol before first use.** Keep the paper's notation.
- Use a neutral tone. No *novel*, *groundbreaking*, *elegant*. Quote comparisons as the paper states them.
- Spell out each acronym on first use: *indistinguishability under chosen-ciphertext attack (IND-CCA)*.
- Parties: Alice/Bob for key establishment, prover/verifier for identification, signer/verifier for signatures.
- **No emoji** anywhere: pages, docs, code, comments, commit messages, issues, PRs.

### 6.3 Maths and diagrams

- MathJax only, for screen-reader accessibility: `$…$` inline, `$$…$$` display. No images of equations, and don't override `html-math-method`.
- Diagrams are optional. Add one only when the paper has a figure illustrating the protocol and it helps the reader.
- Diagrams are ` ```{.tikz fig-alt="…"} ` blocks (syntax in [README](README.md#tikz)). `fig-alt` is required: a one- or two-sentence description for screen readers.
- In TikZ, write symbols as the text does (`\mathfrak` works), and put every library in a single `\usetikzlibrary{…}` line.
- Redraw the paper's figure faithfully. Don't rely on color alone, because dark mode inverts it.

### 6.4 Links and citations

- Cite with `[@key]` or `[@key1; @key2]`.
- Link wiki pages by absolute path: `[FESTA](/schemes/key-establishment/festa.qmd)`. To link a section, add its anchor (the heading in lowercase, spaces → hyphens): `…/csidh.qmd#security-assumptions`.
- Couveignes and Rostovtsev–Stolbunov have no wiki pages, so always link their ePrints: `[Couveignes](https://eprint.iacr.org/2006/291)`, `[Rostovtsev–Stolbunov](https://eprint.iacr.org/2006/145)`.

### 6.5 Bibliography

`references.bib` holds **only papers that introduce a scheme in `schemes.yml`**; follow-up work is linked directly ([§6.6](#66-progress-sections)). `npm run add-scheme` writes new entries in this form, so you rarely edit the file by hand. Three commands keep it consistent:

| Command | Does |
|---|---|
| `npm run format` | Applies the layout, including the braces around titles |
| `npm run verify-bib -- --fix` | Compares entries with Crossref (the published version) and applies the safe fixes: DOI, missing pages/volume/number, capitalization. It lists anything else for you to decide. CI runs it, as advice, on the entries a PR changes. |
| `npm run lint` | Checks everything else, including that every entry is used in `schemes.yml` |

- **Key:** the scheme name in lowercase letters and digits (`poke`, `ksidh`). A paper introducing several schemes has one entry with a joint key (`msidh-mdsidh`).
- **Order:** by year. A new entry goes after the existing entries with the same year.
- **Types:** `@inproceedings` needs `booktitle`; `@article` needs `journal`. Both need `author`, `title`, `year`, and `url`.
- **Venues:** short names (`CRYPTO`, `EUROCRYPT`, `PKC`, …). Put volume and number in their own fields.
- **Year:** the conference year, even if the proceedings appeared later. For journals, the publication year.
- **Authors:** as Crossref lists them, in "First Last" order, with accented letters as Unicode (`Péter`, not `P{\'e}ter`).
- **Title:** as Crossref writes it, capitalization included. Don't add braces: `npm run format` wraps each title in one pair (`title = {{...}}`), so it renders exactly as written instead of being lowercased by Pandoc.
- **URL:** the IACR ePrint page if there is one, otherwise the DOI link. The lint flags duplicate URLs and DOIs.
- **DOI:** the bare DOI of the published version (`doi = {10.1007/978-3-030-03332-3_15}`). For a paper accepted but not yet in proceedings, leave it out; once the proceedings appear, `npm run verify-bib -- --fix <key>` adds it with the pages.

### 6.6 Progress sections

What happened after publication: attacks, security analyses, fixes, parameter changes, and performance improvements. Leave out papers that merely cite the scheme, and surveys.

```markdown
- **2022**: Polynomial-time key recovery for all SIDH parameter sets ([ePrint 2022/975](https://eprint.iacr.org/2022/975)).
```

- One bullet per paper, oldest first. The year is when the result was first made public (usually its ePrint year); within a year, order by ePrint number.
- One neutral sentence per bullet.
- **Link the paper directly**, not with a citation: `([ePrint YYYY/NNNN](https://eprint.iacr.org/YYYY/NNNN))`, or the DOI if there is no ePrint. Follow-up papers don't go in `references.bib`. If the result is itself a listed scheme, link its wiki page and cite its entry: `[M-SIDH](/schemes/key-establishment/msidh.qmd) [@msidh-mdsidh]`.
- A breaking attack **must** be listed.
- Until the section is written: `TODO`, or `TODO: ePrint 2019/890, 2023/779.` listing papers to cover. `TODO: ` lines may stay beside the bullets, for papers still to cover or other reminders, so one entry can be added at a time.

### 6.7 Home-page lists

`schemes.yml` lists **every** in-scope scheme, with or without a page, one line each. The home-page lists are built from it when the site renders, so `index.qmd` holds no scheme lines:

```yaml
key-establishment:
  - {name: SIDH, bib: sidh, disc: torsion=100, broken: 2022}
  - {name: $k$-SIDH, bib: ksidh, disc: torsion=100, broken: 2022}
  - {name: CSIDH, bib: csidh, disc: group-action=100}
```

The home page shows these as `● SIDH (2011–2022)`. The year comes from the `references.bib` entry, and the name links to `schemes/<list>/<name>.qmd` once that page exists.

- **List:** `key-establishment` for key exchange, PKE, KEM, etc.; `digital-signature` for signatures and identification protocols.
- **`name`:** exactly as the paper writes it (`POKÉ`, `$\Pi$-CSIDH`). Markdown and `$maths$` work; values aren't quoted, and can't contain commas, braces or brackets.
- **`bib`:** the `references.bib` key ([§6.5](#65-bibliography)). Add the entry in the same PR.
- **`broken`** (optional): the year of an attack that no parameter change can fix, i.e. the year it became public. It shows as a year range on the home page and as a banner on the scheme's page. Attacks that are fixable go in *Progress*, not here.
- **Order:** the home page sorts by year and keeps the file order within a year, so append a new line at the end of its list (`npm run add-scheme` does this).
- **`disc`:** each technique's share of the scheme, as percentages summing to 100 (e.g. `torsion=100`, `torsion=50 quaternion=50`):
  - `torsion` **torsion points:** publishes or relies on images of torsion points under secret isogenies (SIDH-style, higher-dimensional/Kani).
  - `quaternion` **quaternion algebra:** computes with quaternion orders and ideals via the Deuring correspondence (KLPT, ideal-to-isogeny).
  - `group-action` **group action:** built on a commutative class-group action (CSIDH, CSURF, SCALLOP).

  Write it as `torsion=50 quaternion=50`, with any of these techniques. If you're unsure which apply, ask in the PR; maintainers decide. A new technique is added by the maintainers: its list is `TECHNIQUES` in `site/filters/discs.lua`, which says what else it needs.

### 6.8 Other home-page links

*Getting Started* and community links must be **freely accessible** (books, theses, school recordings or materials, open recurring events), listed chronologically. Maintainers decide what to include.

### 6.9 Don't edit

- Generated (gitignored): `docs/`, `.contributors/`, `.tikz-cache/`, `.quarto/`, `.cache/`.
- Infrastructure (`_quarto.yml`, `scripts/`, `.github/`): open an issue first.

### 6.10 AI tools

Allowed, but **you are the author**: verify every statement against the paper. Don't commit prompts, agent configuration, or downloaded papers.

## 7. Commits and pull requests

- One scheme or fix per PR.
- Imperative commit messages: `Add PIKE key-establishment page`, `Fix degree of phi in QFESTA keygen`. Not `update` or `typos`.
- A PR is merged after maintainer approval and green CI, usually squashed.

## 8. Checklist

`npm test` checks the mechanical rules. You check the rest:

- [ ] `npm test` passes: lint shows 0 errors and no warnings for your files, and no `diff` for your `references.bib` entries (`npm run verify-bib -- --fix <key>` fixes the rest).
- [ ] Every claim is traceable to a cited paper, and every symbol is defined before use.
- [ ] Assumptions are theory only, marked new or borrowed, and borrowed ones link to their wiki page.
- [ ] Every diagram has meaningful `fig-alt` text and matches the paper.
- [ ] Any new `schemes.yml` line has the right list, name and disc.
- [ ] The preview looks right in light and dark mode.
- [ ] Only this scheme's files are changed: the page, `references.bib`, and `schemes.yml`.

---

Contributions are licensed under [CC BY 4.0](LICENSE). Contributors are credited automatically on each page they edit.
