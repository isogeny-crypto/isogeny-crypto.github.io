#!/usr/bin/env python3
"""Check the HTML of every built page (docs/, or the folder given).

  make test-html     (runs: python3 site/tests/test_html.py docs, after make build)

Each page must pass:

  doctype        it starts with <!DOCTYPE html>
  nesting        every element is closed, in order, inside <svg> and <math> too
  attributes     no attribute appears twice on one element
  elements       outside <svg> and <math>, only elements Pandoc's HTML writer
                 or the template produce (ELEMENTS below)
  scripts        only the template's two: the theme script in <head>, and site.js
  forms          a form, input or button only outside <main>: the template's
                 search box and switches, never a page's content
  event handlers no on... attribute anywhere
  link schemes   href and src are http, https, mailto, relative or #...;
                 never javascript:, data: and the like
  own files      what a page loads (src, and <link href>) is the site's own:
                 nothing from another site, not even an image
  policy         the template's Content-Security-Policy, in <head> before any
                 script; its hash for the theme script matches the script
  style          no style attribute, except what Pandoc writes itself: widths of
                 table columns and of ::: {.column width="50%"}, and the
                 alignment of table and MathML cells

Each problem is a message saying where (the page's source), the Error and its
Fix (wiki.message). Then each check runs on a page broken on purpose and must
fail, which shows it can catch the problem. Last, the build's reader is
tested: HTML written in a page must come out as text (pages are built without
raw HTML), and so must HTML in the frontmatter's fields, which the build gives
Pandoc in a metadata file; a YAML block in a page must set nothing (Pandoc
reads no YAML from pages); and the build must refuse a frontmatter or
schemes.yml that breaks the rules keeping them plain text. Controls show that
plain Markdown would pass the HTML through and read the YAML.

Python standard library only. Written from scratch for the wiki.
"""
import base64
import hashlib
import os
import re
import subprocess
import sys
from collections.abc import Callable, Iterable
from html.parser import HTMLParser
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent))
import json  # noqa: E402
import tempfile  # noqa: E402

from build import READER, ROOT, source_problems  # noqa: E402

# Pages are built without raw HTML: every problem here comes from the build.
from wiki import (  # noqa: E402
    BUILD_FIX,
    Problem,
    message,
    read_messages,
    show,
    source_of,
)  # noqa: E402

# A broken case the check let through.
CHECK_FIX = (
    "the check no longer catches this problem: look at what changed in "
    "site/tests/test_html.py, or in the pages it reads, and make the case fail "
    "again."
)

OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "docs"
PANDOC = os.environ.get("PANDOC", "pandoc")
TEMPLATE = (TESTS.parent / "template.html").read_text(encoding="utf-8")
THEME = re.search(r"<head>.*?<script>(.*?)</script>", TEMPLATE, re.S)
if not THEME:
    sys.exit(
        message(
            "site/template.html",
            Problem(
                "the template has no <script> in its <head>.",
                "put the theme script back at the start of <head>.",
            ),
        )
    )
THEME_SCRIPT = THEME.group(1)
POLICY = re.search(
    r'<meta http-equiv="Content-Security-Policy" content="([^"]*)">', TEMPLATE
)
if not POLICY:
    sys.exit("test_html: site/template.html has no Content-Security-Policy")
TEMPLATE_POLICY = POLICY.group(1)
# {page's path in the site: its HTML}
Pages = dict[str, str]
# What a script element is: (in <head>, its src, its text)
Script = tuple[bool, str | None, str]

VOID = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "source",
    "track",
    "wbr",
}
# What Pandoc's HTML5 writer and site/template.html produce, outside <svg> and
# <math>. Media (<video>, <audio>, <iframe>, <embed>, <object>) is left out on purpose.
ELEMENTS = {
    "html",
    "head",
    "body",
    "meta",
    "title",
    "link",
    "script",
    "div",
    "span",
    "p",
    "a",
    "br",
    "hr",
    "img",
    "figure",
    "figcaption",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "header",
    "footer",
    "main",
    "nav",
    "aside",
    "section",
    "article",
    "ul",
    "ol",
    "li",
    "dl",
    "dt",
    "dd",
    "details",
    "summary",
    "em",
    "strong",
    "i",
    "b",
    "u",
    "s",
    "del",
    "ins",
    "mark",
    "small",
    "sub",
    "sup",
    "q",
    "cite",
    "code",
    "pre",
    "kbd",
    "samp",
    "var",
    "abbr",
    "dfn",
    "blockquote",
    "wbr",
    "table",
    "caption",
    "colgroup",
    "col",
    "thead",
    "tbody",
    "tfoot",
    "tr",
    "th",
    "td",
    "form",
    "input",
    "button",
    "svg",
    "math",
}
FORMS = {"form", "input", "button"}
# What a page loads: (element, attribute).
LOADS = {("img", "src"), ("script", "src"), ("link", "href")}
SAFE_URL = re.compile(r"^(https?:|mailto:|#|/|\.|[\w%~-][^:]*$)", re.I)
PANDOC_STYLE = re.compile(
    r"^\s*(width:\s*[\d.]+%|text-align:\s*(left|right|center));?\s*$"
)


class Checker(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.problems: list[Problem] = []
        self.stack: list[str] = []
        self.foreign = 0  # depth inside <svg> or <math>
        self.scripts: list[Script] = []
        self.in_head = False
        self.in_script: Script | None = None  # the script being read
        # Each Content-Security-Policy <meta>: (its content, a script came before)
        self.policies: list[tuple[str, bool]] = []

    def found(self, what: str) -> None:
        """A problem at the current line of the built page."""
        line = self.getpos()[0]
        self.problems.append(
            Problem(f"line {line} of the built page: {what}", BUILD_FIX)
        )

    def start(
        self, tag: str, attrs: list[tuple[str, str | None]], closed: bool
    ) -> None:
        names = [n for n, _ in attrs]
        twice = sorted({n for n in names if names.count(n) > 1})
        if twice:
            self.found(f"<{tag}> has {', '.join(twice)} more than once.")
        if not self.foreign and tag not in ELEMENTS:
            self.found(f"<{tag}> is not an element the wiki's pages use.")
        if tag in FORMS and "main" in self.stack:
            self.found(f"<{tag}> is inside the page's content.")
        given = dict(attrs)
        for name, value in attrs:
            self.check_attribute(tag, name, value or "", given)
        if tag == "meta" and (given.get("http-equiv") or "").lower() == (
            "content-security-policy"
        ):
            if not self.in_head:
                self.found("a Content-Security-Policy is outside <head>.")
            self.policies.append((given.get("content") or "", bool(self.scripts)))
        if tag == "script":
            self.in_script = (self.in_head, given.get("src"), "")
        if tag == "head":
            self.in_head = True
        if tag in ("svg", "math"):
            self.foreign += 1
        if closed or (tag in VOID and not self.foreign):
            if tag in ("svg", "math"):
                self.foreign -= 1
            return
        self.stack.append(tag)

    def check_attribute(
        self, tag: str, name: str, value: str, given: dict[str, str | None]
    ) -> None:
        if name.startswith("on"):
            self.found(f"<{tag}> has an event handler, {name}.")
        if (tag, name) in LOADS and not own_file(value):
            self.found(
                f"<{tag}> {name}={value[:60]!r} loads from another site, but pages "
                "load only the wiki's own files."
            )
        if (
            name in ("href", "src", "xlink:href", "action", "formaction")
            and value
            and not SAFE_URL.match(value.strip())
        ):
            self.found(f"<{tag}> {name}={value[:40]!r} is not a safe link.")
        classes = (given.get("class") or "").split()
        pandoc_style = tag in ("col", "th", "td", "mtd") or (
            tag == "div" and "column" in classes
        )
        if name == "style" and not (pandoc_style and PANDOC_STYLE.match(value)):
            self.found(f"<{tag}> has a style attribute.")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.start(tag, attrs, False)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if not self.foreign and tag not in VOID:
            self.found(f"<{tag}/> is written as self-closing.")
        self.start(tag, attrs, True)

    def handle_data(self, data: str) -> None:
        if self.in_script is not None:
            head, src, text = self.in_script
            self.in_script = (head, src, text + data)

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID and not self.foreign:
            self.found(f"</{tag}> closes an element that has no end.")
            return
        if not self.stack or self.stack[-1] != tag:
            open_ = self.stack[-1] if self.stack else "nothing"
            self.found(f"</{tag}> comes while <{open_}> is open.")
            if tag in self.stack:  # recover: close up to it
                while self.stack and self.stack.pop() != tag:
                    pass
            return
        self.stack.pop()
        if tag in ("svg", "math"):
            self.foreign -= 1
        if tag == "head":
            self.in_head = False
        if tag == "script" and self.in_script is not None:
            self.scripts.append(self.in_script)
            self.in_script = None


def own_file(url: str) -> bool:
    """Whether url is a file of the site: relative, or from its root."""
    url = url.strip()
    return not re.match(r"[a-z][a-z0-9+.-]*:|[/\\]{2}|/\\", url, re.I)


def script_hash(script: str) -> str:
    """The policy's source expression for an inline script."""
    digest = hashlib.sha256(script.encode("utf-8")).digest()
    return f"'sha256-{base64.b64encode(digest).decode()}'"


def check_policy(policy: str, script: str) -> list[str]:
    """Problems with the template's policy for its inline theme script."""
    want = script_hash(script)
    if want in re.split(r"[\s;]+", policy):
        return []
    return [
        message(
            "site/template.html",
            Problem(
                "the Content-Security-Policy's hash is not the theme script's, so "
                "browsers would block the script.",
                f"write {want} in script-src, in place of the old hash.",
            ),
        )
    ]


def check_page(text: str) -> list[Problem]:
    def whole(what: str) -> Problem:
        return Problem(f"the built page: {what}", BUILD_FIX)

    problems = []
    if not text.lstrip().lower().startswith("<!doctype html>"):
        problems.append(whole("it does not start with <!DOCTYPE html>."))
    c = Checker()
    c.feed(text)
    c.close()
    problems += c.problems
    if [p for p, _ in c.policies] != [TEMPLATE_POLICY]:
        problems.append(
            whole(
                "its Content-Security-Policy is not exactly the template's one "
                f"(found {len(c.policies)})."
            )
        )
    elif c.policies[0][1]:
        problems.append(whole("its Content-Security-Policy comes after a script."))
    if c.stack:
        problems.append(
            whole(
                f"elements never closed: {', '.join('<' + t + '>' for t in c.stack)}."
            )
        )
    expected = [(True, None, THEME_SCRIPT)]
    scripts = [(head, src, body) for head, src, body in c.scripts]
    site_js = [
        s
        for s in scripts
        if s[1] and s[1].endswith("js/site.js") and not s[0] and not s[2].strip()
    ]
    theme = [s for s in scripts if s[0] and s[1] is None and s[2] == expected[0][2]]
    if len(scripts) != 2 or len(site_js) != 1 or len(theme) != 1:
        problems.append(
            whole(
                "its scripts are not exactly the template's two "
                f"(found {len(scripts)})."
            )
        )
    return problems


def check_site(pages: Pages) -> list[str]:
    """Every page's problems, as messages naming its source."""
    return [
        message(source_of(name), p)
        for name, text in sorted(pages.items())
        for p in check_page(text)
    ]


def broken(pages: Pages, old: str, new: str, count: int = 1) -> Pages:
    name = "index.html"
    text = pages[name]
    assert old in text, f"{old!r} not in {name}"
    return {**pages, name: text.replace(old, new, count)}


def in_main(snippet: str) -> Callable[[Pages], Pages]:
    return lambda pages: broken(pages, "</main>", snippet + "</main>")


CASES: list[tuple[str, Callable[[Pages], Pages], str]] = [
    ("doctype", lambda p: broken(p, "<!DOCTYPE html>", ""), "<!DOCTYPE html>"),
    ("nesting", in_main("<div><p>open</div>"), "comes while <p> is open"),
    (
        "never closed",
        lambda p: broken(p, "</body>", ""),
        "</html> comes while <body> is open",
    ),
    ("unclosed at end", lambda p: broken(p, "</html>", ""), "elements never closed"),
    ("stray end tag", in_main("</div>"), "</div> comes while"),
    ("svg nesting", in_main("<svg><g></svg>"), "</svg> comes while <g> is open"),
    ("attributes", in_main('<p class="a" class="b">x</p>'), "has class more than once"),
    ("elements", in_main("<marquee>x</marquee>"), "<marquee> is not an element"),
    (
        "iframe",
        in_main('<iframe src="https://example.com"></iframe>'),
        "<iframe> is not an element",
    ),
    ("scripts", in_main("<script>alert(1)</script>"), "not exactly the template's two"),
    ("forms", in_main("<input>"), "<input> is inside the page's content"),
    (
        "event handlers",
        in_main('<span onclick="alert(1)">x</span>'),
        "event handler, onclick",
    ),
    (
        "link schemes",
        in_main('<a href="javascript:alert(1)">x</a>'),
        "is not a safe link",
    ),
    ("data link", in_main('<a href="data:text/html,x">x</a>'), "is not a safe link"),
    (
        "image from another site",
        in_main('<img src="https://example.com/x.png" alt="">'),
        "loads from another site",
    ),
    (
        "image from another site, no scheme",
        in_main('<img src="//example.com/x.png" alt="">'),
        "loads from another site",
    ),
    (
        "stylesheet from another site",
        lambda p: broken(
            p, "</head>", '<link rel="stylesheet" href="https://x.y/s.css">' "</head>"
        ),
        "loads from another site",
    ),
    (
        "no policy",
        lambda p: broken(p, '<meta http-equiv="Content-Security-Policy"', "<meta x"),
        "not exactly the template's one (found 0)",
    ),
    (
        "policy changed",
        lambda p: broken(p, "img-src 'self'", "img-src *"),
        "not exactly the template's one",
    ),
    (
        "policy after a script",
        lambda p: broken(
            p,
            "<head>",
            '<head><script src="js/site.js" defer></script>',
        ),
        "comes after a script",
    ),
    ("style", in_main('<span style="color: red">x</span>'), "has a style attribute"),
    (
        "column style",
        in_main('<div class="column" style="position: fixed">x</div>'),
        "has a style attribute",
    ),
]

RAW = "Text.\n\n<script>alert(1)</script>\n\n<b>bold</b> and `<i>raw</i>`{=html}\n"


def convert(reader: str, text: str = RAW, *args: str) -> str:
    r = subprocess.run(
        [PANDOC, "--from", reader, *args],
        input=text,
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    return r.stdout


def title_html(reader: str) -> str:
    """The <h1> Pandoc writes for a title holding HTML, given in a metadata
    file as build.py gives it."""
    with tempfile.TemporaryDirectory() as tmp:
        meta = Path(tmp) / "frontmatter.json"
        meta.write_text(json.dumps({"title": "<b>bold</b>"}), encoding="utf-8")
        template = Path(tmp) / "t.html"
        template.write_text("<h1>$title$</h1>\n$body$\n", encoding="utf-8")
        return convert(
            reader,
            "Text.\n",
            "--to",
            "html5",
            "--standalone",
            "--template",
            str(template),
            "--metadata-file",
            str(meta),
        )


# A YAML block in the middle of a page, as a contributor might hide one.
YAML_BLOCK = "Text.\n\n---\ncontributors: Fake Person\n---\n\nMore.\n"


def yaml_meta(reader: str) -> object:
    """The metadata Pandoc reads from YAML_BLOCK."""
    return json.loads(convert(reader, YAML_BLOCK, "--to", "json") or "{}").get("meta")


TEST = "site/tests/test_html.py"


def test_problem(error: str, fix: str = CHECK_FIX) -> list[str]:
    return [message(TEST, Problem(error, fix))]


def check_reader(report: Callable[[bool, str, Iterable[str]], None]) -> None:
    """The build's reader keeps HTML and YAML in pages as text."""
    out = convert(READER, RAW, "--to", "html5")
    leaked = [t for t in ("<script", "<b>", "<i>") if t in out]
    report(
        not leaked,
        "the build's reader shows HTML in a page as text",
        (
            test_problem(
                f"the build's reader passed HTML through: {', '.join(leaked)}.",
                "raw HTML must stay off in READER, in site/build.py: check its "
                "extensions, which a Pandoc upgrade may change.",
            )
            if leaked
            else []
        ),
    )
    plain = convert("markdown", RAW, "--to", "html5")
    report(
        "<script" in plain and "<i>" in plain,
        "control: plain Markdown passes raw HTML through",
        (
            []
            if "<script" in plain
            else test_problem(
                "plain Markdown escaped the HTML too, so the test above proves "
                "nothing.",
                "check how this Pandoc reads raw HTML, and change the control to "
                "match.",
            )
        ),
    )
    built, control = title_html(READER), title_html("markdown")
    ok = "&lt;b&gt;" in built and "<b>" in control
    report(
        ok,
        "HTML in the frontmatter's title shows as text (control: Markdown passes it)",
        (
            []
            if ok
            else test_problem(
                f"the build's reader wrote {built!r}; Markdown wrote {control!r}.",
                "the title must reach the page as text: check how site/build.py gives "
                "the frontmatter to Pandoc.",
            )
        ),
    )
    read, control_meta = yaml_meta(READER), yaml_meta("markdown")
    ok = read == {} and bool(control_meta)
    report(
        ok,
        "a YAML block in a page sets nothing (control: Markdown reads it)",
        (
            []
            if ok
            else test_problem(
                f"the build's reader read {read!r}; Markdown read {control_meta!r}.",
                "Pandoc must read no YAML from pages: check READER in site/build.py.",
            )
        ),
    )
    found = source_problems(
        [("a.md", "---\ntitle: A\nb: &b [*a, *a]\n---\n"), ("b.md", "Text.\n")],
        "key-establishment:\n  - {name: &x Y, bib: y, disc: torsion=100}\n",
    )
    wanted = [
        "a.md:3:\nError: the frontmatter can hold only",
        "b.md:1:\nError: the page doesn't start with its frontmatter",
        "schemes.yml:2:\nError:",
    ]
    missing = [
        w.split("\n")[0] for w in wanted if not any(f.startswith(w) for f in found)
    ]
    report(
        not missing,
        "the build refuses YAML syntax in a frontmatter or schemes.yml",
        (
            test_problem(
                f"the build did not refuse what it must, at {', '.join(missing)}.",
                "check source_problems in site/build.py, and the helpers it uses in "
                "site/tools/wiki.py.",
            )
            if missing
            else []
        ),
    )


def main() -> None:
    pages = {
        p.relative_to(OUT).as_posix(): p.read_text(encoding="utf-8")
        for p in OUT.rglob("*.html")
    }
    if not pages:
        sys.exit(
            message(
                "test_html",
                Problem(f"there is no built site in {OUT}.", "run `make build` first."),
            )
        )
    failures = 0

    def report(ok: bool, label: str, details: Iterable[str] = ()) -> None:
        nonlocal failures
        failures += not ok
        print(f"{'ok  ' if ok else 'FAIL'}  {label}")
        if details:
            print(show(list(details)) + "\n")

    problems = check_policy(TEMPLATE_POLICY, THEME_SCRIPT)
    report(not problems, "the policy's hash matches the theme script", problems)
    changed = check_policy(TEMPLATE_POLICY, THEME_SCRIPT + " ")
    report(
        bool(changed) and script_hash(THEME_SCRIPT + " ") in changed[0],
        "broken: theme script changed, policy not",
        (
            []
            if changed
            else test_problem("a changed theme script still matched the policy.")
        ),
    )
    problems = check_site(pages)
    report(not problems, f"every built page passes ({len(pages)} pages)", problems[:20])
    found = check_site(in_main("<marquee>x</marquee>")(pages))
    ok = bool(found) and all(len(read_messages(f)) == 1 for f in found)
    report(
        ok,
        "each problem is written as where, Error and Fix",
        (
            []
            if ok
            else test_problem("a problem is not in the form wiki.message writes.")
            + found[:1]
        ),
    )
    for label, change, expected in CASES:
        found = check_site(change(pages))
        caught = any(expected in p for p in found)
        report(
            caught,
            f"broken: {label}",
            (
                []
                if caught
                else test_problem(f"broken: {label}: no problem says {expected!r}.")
                + found[:5]
            ),
        )
    check_reader(report)
    if failures:
        sys.exit(f"{failures} HTML test(s) failed.")
    print("all HTML tests passed")


if __name__ == "__main__":
    main()
