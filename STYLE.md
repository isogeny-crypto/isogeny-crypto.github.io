# Style

What a scheme page contains, and how it is written. [CONTRIBUTING.md](CONTRIBUTING.md) says how to send a change; its *Principles* are the reasons behind these rules. `make lint` checks the rules a program can check, and its messages name the section here that says more.

## Page structure

`make new-page` starts a page from its list's template, with these `##` sections in this order. Each starts as a `TODO` line saying what to write.

| Section | Content |
|---|---|
| **Overview** | **One paragraph**, plain English: the problem, what the scheme builds on, and its key idea. Cites the introducing paper. |
| **Scheme Design** | The algorithms in the paper's order and with its names, as `###` subsections. Key establishment: parameters, then keygen, encrypt or encapsulate, decrypt or decapsulate. Signatures: parameters, keygen, the identification protocol, sign, verify, naming the transform used (Fiat–Shamir, …). |
| **Security Assumptions** | Theory only: the security notion proved (such as IND-CPA, or sEUF-CMA in the QROM), then one bullet per hardness assumption with its **name**, a precise statement, and whether it is **new** or **borrowed**. A borrowed assumption links to the page of the scheme that introduced it (`/schemes/<list>/<scheme>.md#security-assumptions`); if that scheme has no page yet, write `TODO` in place of the link. No attack costs, parameter conditions or implementation remarks: attacks belong in *Progress*, and parameter conditions in *Scheme Design*. |
| **Progress** | As in [Progress](#progress). |

- **`TODO`** marks what is still to come: a paragraph `TODO`, or `TODO: …` saying what to write or where to look (`TODO: ePrint 2019/1288.`). It may stand alone in a section not yet written, or beside written paragraphs in any section. No section is left empty: write it, or write `TODO`. The Overview is the one section that must be written, with at least one paragraph that doesn't start with `TODO` and cites the scheme's paper.
- **Frontmatter**, the lines between the two `---` at the top: `title` is the name exactly as the paper writes it. `subtitle` is the name's expansion as the paper writes it (such as `binary SIDH`). `date` is the date the page was created (`YYYY-MM-DD`). These three fields only, one line each.
- **Broken schemes:** don't add a banner. A page whose `schemes.yml` line has `broken: YEAR` gets *Broken in YEAR: see Progress.* above its Overview by itself.
- **Don't add** `#` headings, hand-numbered headings, a *References* section, HTML or HTML comments: the first three are generated, and pages are built without HTML.

## Writing

- Write for researchers. Every claim must be **traceable to a cited paper**. Never guess: leave the point out, or write `TODO`.
- **Define every symbol before its first use.** Keep the paper's notation.
- Use a neutral tone. No *novel*, *groundbreaking*, *elegant*. Quote comparisons as the paper states them.
- Spell out each acronym on first use: *indistinguishability under chosen-ciphertext attack (IND-CCA)*.
- Parties: Alice and Bob for key establishment, prover and verifier for identification, signer and verifier for signatures.
- American spelling. **No emoji** anywhere: pages, commit messages, issues, pull requests.
- One paragraph per line, with no line-width limit. [Pandoc's manual](https://pandoc.org/MANUAL.html#pandocs-markdown) and [markdownguide.org](https://www.markdownguide.org/) cover the Markdown itself.

## Math and diagrams

**Math** is LaTeX: `$…$` inline, `$$…$$` displayed. The build turns it into MathML, which browsers show and screen readers can read, so no images of equations. For help with LaTeX: [learnlatex.org](https://www.learnlatex.org/), [Detexify](https://detexify.kirelabs.org/classify.html) (draw a symbol, get its command) and the [CodeCogs equation editor](https://editor.codecogs.com/).

**Diagrams** are optional. Add one only when the paper has a figure that illustrates the protocol and it helps the reader. Redraw the figure faithfully in TikZ, never copy it as an image, and cite the paper it comes from.

- A diagram is a block that starts ` ```{.tikz fig-alt="…"} ` and ends ` ``` `, holding a `tikzpicture` or `tikzcd` environment. `make preview` shows it as it will be published.
- **`fig-alt` is required:** one or two sentences describing the diagram, for readers who can't see it. Lint fails without it, or while it is `TODO`.
- The packages are `amsmath`, `amssymb`, `tikz` and `tikz-cd`, as on Overleaf, so `\mathfrak` and the other AMS fonts work. Load TikZ libraries with `\usetikzlibrary{…}` inside the block.
- A diagram only draws: it can't read other files, read the environment or run commands, and the build stops with a message if it tries. It is compiled with LuaLaTeX, but pdfLaTeX on Overleaf shows it the same.
- **Colors** come from the wiki's palette, which works in light and dark mode: `blue`, `teal`, `brown`, `purple`, `magenta`, black and white, and for areas a light tint of one of them, at most 20 (`teal!15`). TeX's own colors fail the build. Don't let color be the only difference: use a line style or a label too.
- For help with TikZ: [tikz.dev](https://tikz.dev/) (the manual), [quiver](https://q.uiver.app/) (draws commutative diagrams and writes the `tikz-cd`), and [Mathcha](https://www.mathcha.io/).

## Links and citations

- **Cite** the scheme's paper with `[@key]`, or several with `[@key1; @key2]`. The key is the paper's entry in `references.bib` (CONTRIBUTING.md, *Bibliography*).
- **Link wiki pages** by their path from the top of the repository: `[FESTA](/schemes/key-establishment/festa.md)`. To link a section, add its anchor, the heading in lowercase with spaces as hyphens: `/schemes/key-establishment/csidh.md#security-assumptions`. A page links to another scheme's page rather than citing its paper.
- **Links that leave the wiki** go only to stable archives: eprint.iacr.org, hal.science, arxiv.org and doi.org. Any other link is an exception a reviewer decides, listed in `site/external-links.txt` with its page and reason; lint says when one is needed. Pages load nothing from other sites.
- Couveignes and Rostovtsev–Stolbunov have no wiki pages, so link their ePrints: `[Couveignes](https://eprint.iacr.org/2006/291)`, `[Rostovtsev–Stolbunov](https://eprint.iacr.org/2006/145)`.

## Progress

What happened after publication: attacks, security analyses, fixes, parameter changes and performance improvements. Leave out papers that merely cite the scheme, and surveys. Anyone may add an entry.

```markdown
- **2022**: Polynomial-time key recovery for all SIDH parameter sets ([ePrint 2022/975](https://eprint.iacr.org/2022/975)).
```

- **Bullets only:** one bullet per paper, oldest first. The year is when the result was first made public (usually its ePrint year); within a year, order by ePrint number.
- One neutral sentence per bullet.
- **Link the paper directly,** not with a citation: `([ePrint YYYY/NNNN](https://eprint.iacr.org/YYYY/NNNN))`, or its DOI if there is no ePrint. Follow-up papers don't go in `references.bib`. If the result is itself a listed scheme, link its page and cite its entry: `[M-SIDH](/schemes/key-establishment/msidh.md) [@msidh-mdsidh]`.
- A breaking attack **must** be listed.
- Until the section is written: `TODO`, or `TODO: ePrint 2019/890, 2023/779.` listing papers to cover. `TODO:` lines may stay beside the bullets, for papers still to cover, so one entry can be added at a time.

## Page checklist

`make test` checks the rules a program can check. You check the rest:

- [ ] `make test` passes: lint shows no errors and no warnings for your files, and no `diff` for your `references.bib` entries (`make verify-bib ARGS='--fix KEY'` fixes the rest).
- [ ] Every claim is traceable to a cited paper, and every symbol is defined before use.
- [ ] Assumptions are theory only, marked new or borrowed, and borrowed ones link to their page.
- [ ] Every diagram has a meaningful `fig-alt` and matches the paper.
- [ ] Any new `schemes.yml` line has the right list, name and disc (CONTRIBUTING.md, *Home-page lists*).
- [ ] The page looks right in `make preview`, in light and dark mode.
- [ ] Only this scheme's files are changed: the page, `references.bib` and `schemes.yml`.
