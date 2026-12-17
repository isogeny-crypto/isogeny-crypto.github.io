#!/usr/bin/env python3
"""Check that what the code and the guides point to in the guides exists.

  make test-docs     (part of make test)

Messages, comments and the guides send readers to a guide's section by name,
such as STYLE.md, "Page structure" (lint's messages, from DOCS in wiki.py) or
CONTRIBUTING.md, *Home-page lists*, and link to sections by anchor, such as
STYLE.md#progress. A renamed or moved heading would leave them pointing at
nothing, and no other check would notice. This checks, in the guides, the
code, the workflows and the GitHub templates (FILES):

  * every section named as FILE.md, "Heading" or FILE.md, *Heading* is a
    heading of that guide;
  * every link to FILE.md#anchor, or to #anchor inside a guide, is the anchor
    GitHub gives one of that guide's headings (lowercase, punctuation dropped,
    spaces as hyphens, a repeated heading numbered -1, -2, ...);
  * README.md and CONTRIBUTING.md each have their Principles heading;
  * README.md's Requirements names exactly the TeX files the build checks
    for (TEX_FILES in site/build.py), so the guide can't fall behind.

The check must pass on the repository. Then each control breaks one thing in
a copy of the text, and the check must report it, which shows it can fail.

Python standard library only. Written from scratch for the wiki.
"""
import re
import sys
from collections import Counter
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "tools"))
sys.path.insert(0, str(TESTS.parent))
from build import TEX_FILES  # noqa: E402
from wiki import ROOT, test_failure  # noqa: E402

TEST = "site/tests/test_docs.py"

GUIDES = (
    "README.md",
    "CONTRIBUTING.md",
    "STYLE.md",
    "MAINTAINING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
)
# Where references to the guides are looked for, as globs from the root.
FILES = GUIDES + (
    "site/README.md",
    "site/**/*.py",
    "site/**/*.lua",
    "Makefile",
    "schemes.yml",
    ".github/**/*.yml",
    ".github/**/*.md",
)
NAME = "(README|CONTRIBUTING|STYLE|MAINTAINING|SECURITY|CODE_OF_CONDUCT)\\.md"
# FILE.md, "Heading" or FILE.md, *Heading*: one character class each, so
# linear time.
SECTION = re.compile(NAME + r', (?:"([^"\n]+)"|\*([^*\n]+)\*)')
# [text](FILE.md#anchor), [text](#anchor), and .../blob/main/FILE.md#anchor.
ANCHOR = re.compile(r"(?:\]\(|/blob/main/)(?:" + NAME + r")?#([^)\s>]+)")
HEADING = re.compile(r"#{1,6} +(.+?) *#* *$")
PRINCIPLES = {"README.md": "Principles", "CONTRIBUTING.md": "Principles"}
TEX_FILE = re.compile(r"`([\w-]+\.(?:cls|sty|def|tfm|pro))`")


def headings(text: str) -> list[str]:
    """The headings' text, outside fenced code, without emphasis or code marks."""
    found, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and (m := HEADING.match(line)):
            found.append(m.group(1).replace("*", "").replace("`", ""))
    return found


def anchors(names: list[str]) -> set[str]:
    """The anchors GitHub gives these headings, in order."""
    seen: Counter[str] = Counter()
    out = set()
    for name in names:
        slug = "".join(c for c in name.lower() if c.isalnum() or c in " -_")
        slug = slug.replace(" ", "-")
        out.add(slug if not seen[slug] else f"{slug}-{seen[slug]}")
        seen[slug] += 1
    return out


def problems(texts: dict[str, str]) -> list[str]:
    """What's wrong, one line each, for {path: text}."""
    heads = {g: headings(texts.get(g, "")) for g in GUIDES}
    slugs = {g: anchors(h) for g, h in heads.items()}
    found = []
    for path, text in sorted(texts.items()):
        for n, line in enumerate(text.splitlines(), 1):
            for m in SECTION.finditer(line):
                guide, section = m.group(1) + ".md", m.group(2) or m.group(3)
                if section not in heads[guide]:
                    found.append(f'{path}:{n}: {guide} has no section "{section}".')
            for m in ANCHOR.finditer(line):
                guide = m.group(1) + ".md" if m.group(1) else path
                if guide in slugs and m.group(2) not in slugs[guide]:
                    found.append(f"{path}:{n}: {guide} has no anchor #{m.group(2)}.")
    found.extend(tex_files_problems(texts.get("README.md", "")))
    for guide, section in PRINCIPLES.items():
        if section not in heads[guide]:
            found.append(f'{guide}: its "{section}" heading is missing.')
    return found


def tex_files_problems(readme: str) -> list[str]:
    """Where README.md's Requirements and build.TEX_FILES disagree."""
    start = readme.find("\n## Requirements")
    end = readme.find("\n## ", start + 1)
    listed = set(TEX_FILE.findall(readme[start:end] if start >= 0 else ""))
    wanted = {f for files in TEX_FILES.values() for f in files}
    problems = []
    if wanted - listed:
        problems.append(
            "README.md: Requirements doesn't list "
            + ", ".join(sorted(wanted - listed))
            + ", which the build checks for (TEX_FILES in site/build.py)."
        )
    if listed - wanted:
        problems.append(
            "README.md: Requirements lists "
            + ", ".join(sorted(listed - wanted))
            + ", which the build doesn't check for (TEX_FILES in site/build.py)."
        )
    return problems


def read_all() -> dict[str, str]:
    """{path: text} for FILES, but this test, whose controls are broken on purpose."""
    files = sorted({f for g in FILES for f in ROOT.glob(g) if f.is_file()})
    texts = {
        f.relative_to(ROOT).as_posix(): f.read_text(encoding="utf-8") for f in files
    }
    texts.pop(TEST, None)
    return texts


def main() -> None:
    texts = read_all()
    failures = 0
    found = problems(texts)
    print(f"{'ok  ' if not found else 'FAIL'}  the repository ({len(texts)} files)")
    for p in found:
        failures += 1
        print(
            test_failure(
                TEST,
                p,
                "rename the reference or the link to the heading as it is now, or "
                "put the heading back.",
            )
            + "\n"
        )
    controls = {
        "a section that isn't there": (
            "site/tools/x.py",
            'see STYLE.md, "No such section".',
            'STYLE.md has no section "No such section"',
        ),
        "a section in italics that isn't there": (
            ".github/x.yml",
            "CONTRIBUTING.md, *No such section*.",
            'CONTRIBUTING.md has no section "No such section"',
        ),
        "a link to a missing anchor": (
            "README.md",
            "[the guide](CONTRIBUTING.md#6-rules)",
            "CONTRIBUTING.md has no anchor #6-rules",
        ),
        "a link inside a guide to a missing anchor": (
            "STYLE.md",
            "[here](#no-such-anchor)",
            "STYLE.md has no anchor #no-such-anchor",
        ),
        "a missing Principles heading": (
            "README.md",
            None,
            'README.md: its "Principles" heading is missing',
        ),
        "a TeX file README.md doesn't list": (
            "README.md",
            "drop:`xcolor.sty`",
            "Requirements doesn't list xcolor.sty",
        ),
    }
    for label, (path, line, want) in controls.items():
        copy = dict(texts)
        if line is None:
            copy[path] = copy[path].replace("## Principles", "## Aims")
        elif line.startswith("drop:"):
            copy[path] = copy[path].replace(line[5:], "")
        else:
            copy[path] = copy.get(path, "") + "\n" + line + "\n"
        caught = any(want in p for p in problems(copy))
        failures += not caught
        print(f"{'ok  ' if caught else 'FAIL'}  control: {label}")
        if not caught:
            print(test_failure(TEST, f"control '{label}' was not reported.") + "\n")
    good = anchors(["One-time setup", "Don't edit", "One-time setup"])
    ok = good == {"one-time-setup", "dont-edit", "one-time-setup-1"}
    failures += not ok
    print(f"{'ok  ' if ok else 'FAIL'}  anchors as GitHub makes them")
    if failures:
        sys.exit(f"{failures} docs test(s) failed.")
    print("test_docs: all passed.")


if __name__ == "__main__":
    main()
