#!/usr/bin/env python3
"""Test the diagram filter (site/filters/tikz.lua): its safety settings, its
SVG check, and the ids and sizes it gives diagrams on a page.

  make test-diagrams     (runs: python3 site/tests/test_diagrams.py)

Each site/tests/diagrams/*.md file holds ```{.tikz ...} blocks with two extra
attributes, which the filter ignores:

  expect="build"    the block must build. All such blocks in a file are built
                    together as one page, so their ids must not clash.
  expect="reject"   the block must fail on its own page, with `error="..."`
                    in the message, written as where, Error and Fix
                    (wiki.message), and leave nothing in the cache; with
                    `limit="SECONDS"`, within that time.
  expect="harmless" the block, on its own page, must have no effect outside
                    its folder (no marker, no canary), whether it builds or
                    not; if it fails, its message is written as where, Error
                    and Fix. For what the engine ignores, such as \\write18 in
                    LuaTeX.

In the source, @CANARY@ becomes the absolute path of a file holding a random
value, the canary, and @MARKER@ the absolute path of a file that must never
appear. The canary must appear nowhere: not in the messages, the output or the
cache. Its file holds \\errmessage{LEAKED-<canary>}, so a diagram that reads it
and uses what it read stops with the canary in TeX's error, which the filter
quotes: a leak is seen even when the text is drawn as outlines in the SVG.
`control="read"` also compiles the block with the same LaTeX but without the
protection (no sandbox, no --safer), and the canary must then appear in
LaTeX's output: this proves the file is really read, so the test is not
passing for some other reason.

The build checks, before anything else, that TeX Live holds the files the
diagrams need (build.TEX_FILES), and dvilualatex's format: with a stand-in
kpsewhich that finds all but xcolor.sty, it must name xcolor.sty alone and
find the format, and with one that finds nothing, name every file and miss
the format. And Pandoc, and so LaTeX and dvisvgm, must be given only what
the programs need from the environment: tokens and other variables are left
out.

Last, a diagram that never finishes must be stopped by the build's time
limit (PAGE_TIME_LIMIT, set short here), with a message naming the page,
nothing cached, and no LaTeX left running; and a cache folder that can't be
created must stop the filter with a plain message, not a traceback.

Every test uses fresh temporary folders, never the real diagram cache.
Python standard library only. Written from scratch for the wiki.
"""
import os
import re
import secrets
import subprocess
import time
import sys
import tempfile
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SITE = TESTS.parent
FILTER = SITE / "filters" / "tikz.lua"
sys.path.insert(0, str(SITE))
from build import (  # noqa: E402
    TEX_FILES,
    check_tools,
    has_format,
    missing_tex_files,
    run_limited,
    time_limit,
    too_slow,
    tool_environment,
)
from wiki import quoted, read_messages, test_failure  # noqa: E402

TEST = "site/tests/test_diagrams.py"

PANDOC = os.environ.get("PANDOC", "pandoc")
LATEX = os.environ.get("LATEX", "dvilualatex")

BLOCK = re.compile(r"^```\{\.tikz([^\n]*)\}\n(.*?)\n```", re.M | re.S)
ATTR = re.compile(r'([\w-]+)="([^"]*)"')


def blocks(md: Path) -> Iterator[tuple[str, dict[str, str], str]]:
    for header, src in BLOCK.findall(md.read_text(encoding="utf-8")):
        attrs = dict(ATTR.findall(header))
        yield header, attrs, src


def preamble() -> str:
    """The filter's LaTeX preamble, so the control compiles exactly what the
    filter does."""
    m = re.search(
        r"local PREAMBLE = \[\[\n(.*?)\]\]", FILTER.read_text(encoding="utf-8"), re.S
    )
    if not m:
        sys.exit("test_diagrams: no PREAMBLE found in site/filters/tikz.lua")
    return m.group(1)


def files_in(folder: Path) -> list[Path]:
    return [p for p in Path(folder).rglob("*") if p.is_file()]


def run_page(
    name: str, body: str, fill: Callable[[str], str], limit: float | None = None
) -> tuple[int, str, str, list[str]]:
    """Build one page with the filter alone, with the build's time limit (or
    `limit` seconds). Returns (code, messages, html, the cached files' text);
    a build stopped for time has code -1 and the build's message."""
    limit = limit or time_limit()
    with tempfile.TemporaryDirectory() as tmp:
        root, cache = Path(tmp) / "wiki", Path(tmp) / "cache"
        root.mkdir()
        page = root / name
        page.write_text(fill(body), encoding="utf-8")
        out = root / "out.html"
        # Pandoc's temporary folders (the diagram's) go in tmp too, so
        # left_running() can find a LaTeX that is still at work there.
        env = {
            **os.environ,
            "TIKZ_CACHE": str(cache),
            "WIKI_ROOT": str(root),
            "TMPDIR": tmp,
        }
        for var in ("openin_any", "openout_any", "shell_escape"):
            env.pop(var, None)
        r = run_limited(
            [
                PANDOC,
                str(page),
                "--from",
                "markdown",
                "--to",
                "html5",
                "--lua-filter",
                str(FILTER),
                "-o",
                str(out),
            ],
            limit,
            cwd=root,
            env=env,
        )
        html = out.read_text(encoding="utf-8") if out.exists() else ""
        cached = (
            [p.read_text(encoding="utf-8", errors="replace") for p in files_in(cache)]
            if cache.exists()
            else []
        )
        if r is None:
            return -1, too_slow(name, limit, True), html, cached
        return r.returncode, r.stdout + r.stderr, html, cached


def left_running(folder: str) -> list[str] | None:
    """Programs still working in `folder` or below it; None where /proc, which
    lists them, doesn't exist (not Linux)."""
    if not Path("/proc/self").exists():
        return None
    found = []
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            cwd = os.readlink(proc / "cwd")
            name = (proc / "comm").read_text(encoding="utf-8").strip()
        except OSError:
            continue  # gone, or not ours
        if cwd.startswith(folder):
            found.append(f"{name} (process {proc.name})")
    return found


# A diagram whose TeX never finishes, and the time limit it is given here.
LOOP = "\\tikz\\draw (0,0) -- (1,1);\n\\loop\\iftrue\\repeat"
LOOP_LIMIT = 3.0


def check_time_limit() -> list[str]:
    """Problems with stopping a diagram that never finishes."""
    with tempfile.TemporaryDirectory() as tmp:
        start = time.monotonic()
        before, tempfile.tempdir = tempfile.tempdir, tmp  # run_page's folder in tmp
        try:
            code, messages, _, cached = run_page(
                "loop.md",
                f'```{{.tikz fig-alt="Test: never finishes."}}\n{LOOP}\n```',
                lambda text: text,
                limit=LOOP_LIMIT,
            )
        finally:
            tempfile.tempdir = before
        took = time.monotonic() - start
        time.sleep(0.5)  # let the stopped programs go
        still = left_running(tmp)
    problems = []
    if code != -1:
        problems.append(f"the build was not stopped (exit code {code}):\n{messages}")
    elif (
        "loop.md:\nError: building this page was stopped after 3 seconds"
        not in messages
    ):
        problems.append(f"the message does not name the page and the limit: {messages}")
    if took > LOOP_LIMIT + 10:
        problems.append(f"stopping took {took:.0f} s for a limit of {LOOP_LIMIT:g} s")
    if cached:
        problems.append("the diagram was cached")
    if still:
        problems.append(f"still running: {', '.join(still)}")
    elif still is None:
        print("note  programs left running are not checked here (no /proc)")
    return problems


def control(src: str, fill: Callable[[str], str], canary: str) -> bool:
    """Whether the canary is read when compiled without the protection: shell
    escape off, but no sandbox and no --safer."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "d.tex").write_text(
            preamble() + fill(src) + "\n\\end{document}\n", encoding="utf-8"
        )
        env = {
            k: v
            for k, v in os.environ.items()
            if k not in ("openin_any", "openout_any")
        }
        r = subprocess.run(
            [
                LATEX,
                "-no-shell-escape",
                "-interaction=nonstopmode",
                "-halt-on-error",
                "d.tex",
            ],
            cwd=tmp,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        log = Path(tmp) / "d.log"
        text = r.stdout + (log.read_text("utf-8", "replace") if log.exists() else "")
        return canary in text


def check_built(html: str, count: int) -> list[str]:
    """Problems with the diagrams on a built page."""
    problems = []
    figures = re.findall(r'<figure class="tikz-diagram".*?</figure>', html, re.S)
    if len(figures) != count:
        return [f"expected {count} diagrams on the page, found {len(figures)}"]
    ids = re.findall(r"\sid=['\"]([^'\"]+)", html)
    dup = sorted(k for k, v in Counter(ids).items() if v > 1)
    if dup:
        problems.append(f"ids used twice on the page: {', '.join(dup[:5])}")
    for n, fig in enumerate(figures, 1):
        fig_ids = re.findall(r"\sid=['\"]([^'\"]+)", fig)
        wrong = [i for i in fig_ids if not i.startswith(f"tikz{n}-")]
        if wrong:
            problems.append(
                f"diagram {n}: ids without the prefix tikz{n}-: {', '.join(wrong[:5])}"
            )
        missing = set(re.findall(r"href=['\"]#([^'\"]+)", fig)) - set(fig_ids)
        if missing:
            names = ", ".join(sorted(missing)[:5])
            problems.append(f"diagram {n}: links to ids it does not have: {names}")
        size = re.search(r"<svg[^>]*\swidth='([^']*)'[^>]*\sheight='([^']*)'", fig)
        if not size or not all(re.fullmatch(r"\d+\.\d+em", v) for v in size.groups()):
            problems.append(f"diagram {n}: width and height are not in em")
        for bad in ("<style", "<script", "<?xml", "<!--"):
            if bad in fig:
                problems.append(f"diagram {n}: contains {bad}")
    return problems


def check_bad_cache() -> list[str]:
    """Problems with the message when the cache folder can't be created."""
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "file").write_text("", encoding="utf-8")
        (Path(tmp) / "p.md").write_text("Text.\n", encoding="utf-8")
        r = run_limited(
            [PANDOC, "p.md", "--to", "html5", "--lua-filter", str(FILTER)],
            time_limit(),
            cwd=Path(tmp),
            env={**os.environ, "TIKZ_CACHE": str(Path(tmp) / "file" / "cache")},
        )
    if r is None:
        return ["Pandoc ran out of time"]
    problems = []
    if r.returncode != 1:
        problems.append(f"exit code {r.returncode}, not 1")
    if "Error: tikz.lua could not create the diagram cache" not in r.stderr:
        problems.append("the message does not say the cache can't be created")
    if "traceback" in r.stderr.lower():
        problems.append("it printed a traceback")
    if problems:
        problems.append("messages:\n          " + r.stderr.strip())
    return problems


def check_rejected(
    name: str,
    header: str,
    attrs: dict[str, str],
    src: str,
    fill: Callable[[str], str],
    canary: str,
    marker: Path,
) -> list[str]:
    """Problems with one diagram that must be rejected."""
    marker.unlink(missing_ok=True)
    code, messages, html, cached = run_page(
        name,
        f"```{{.tikz{header}}}\n{src}\n```",
        fill,
        float(attrs["limit"]) if "limit" in attrs else None,
    )
    problems = []
    if code == 0:
        problems.append("the diagram built, but it must be rejected")
    if f"{name}, diagram 1 (" not in messages:
        problems.append("the message does not name the page and the diagram")
    if not any(
        m.where.startswith(f"{name}, diagram 1 (") for m in read_messages(messages)
    ):
        problems.append("the message is not written as where, Error and Fix")
    if attrs.get("error", "") not in messages:
        problems.append(f"the message does not contain {attrs.get('error')!r}")
    if cached:
        problems.append("the rejected diagram was cached")
    if any(canary in t for t in (messages, html, *cached)):
        problems.append("the canary leaked: the file outside was read")
    if marker.exists():
        problems.append("the file the diagram tried to create exists")
    if attrs.get("control") == "read" and not control(src, fill, canary):
        problems.append(
            "control: without the sandbox, the canary did not appear in LaTeX's "
            "output either, so this test proves nothing on this system"
        )
    if problems:
        problems.append(
            "messages:\n          " + messages.strip().replace("\n", "\n          ")
        )
    return problems


def check_harmless(
    name: str,
    header: str,
    src: str,
    fill: Callable[[str], str],
    canary: str,
    marker: Path,
) -> list[str]:
    """Problems with one diagram that must have no effect outside its folder."""
    marker.unlink(missing_ok=True)
    code, messages, html, cached = run_page(
        name, f"```{{.tikz{header}}}\n{src}\n```", fill
    )
    problems = []
    if marker.exists():
        problems.append("the file the diagram tried to create exists")
    if any(canary in t for t in (messages, html, *cached)):
        problems.append("the canary leaked: the file outside was read")
    if code and not any(
        m.where.startswith(f"{name}, diagram 1 (") for m in read_messages(messages)
    ):
        problems.append("it failed, but the message is not where, Error and Fix")
    if problems:
        problems.append(
            "messages:\n          " + messages.strip().replace("\n", "\n          ")
        )
    return problems


def check_tex_files() -> list[str]:
    """Problems with build.missing_tex_files and build.has_format, run on
    stand-in kpsewhich programs (scripts, so a Unix system: check_tools has
    already refused native Windows)."""
    wanted = [f for files in TEX_FILES.values() for f in files]
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        for name, hides, want in (
            ("no-xcolor", ["xcolor.sty"], ["xcolor.sty"]),
            ("nothing", [*wanted, "dvilualatex.fmt"], wanted),
        ):
            fake = Path(tmp) / f"kpsewhich-{name}"
            fake.write_text(
                f"#!{sys.executable}\n"
                "import sys\n"
                f"for a in sys.argv[1:]:\n"
                f"    if a not in {hides!r}:\n"
                "        print('/texmf/' + a)\n",
                encoding="utf-8",
            )
            fake.chmod(0o755)
            got = missing_tex_files(str(fake))
            if got != want:
                problems.append(f"{name}: missing {got}, expected {want}")
            has = has_format(str(fake))
            if has != (name == "no-xcolor"):
                problems.append(f"{name}: has_format gave {has}, expected {not has}")
    return problems


def check_environment() -> list[str]:
    """Problems with build.tool_environment: what Pandoc, LaTeX and dvisvgm
    are given must keep the variables in TOOL_ENVIRONMENT and those starting
    LC_ or TEXMF, and drop the rest: tokens, SSH_AUTH_SOCK, TEXINPUTS,
    openout_any."""
    given = {
        "PATH": "/usr/bin",
        "HOME": "/home/x",
        "LC_ALL": "C.UTF-8",
        "TEXMFHOME": "/home/x/texmf",
        "LATEX": "dvilualatex",
        "GITHUB_TOKEN": "secret",
        "GH_TOKEN": "secret",
        "SSH_AUTH_SOCK": "agent.sock",
        "AWS_SECRET_ACCESS_KEY": "secret",
        "openout_any": "a",
        "TEXINPUTS": "/elsewhere:",
    }
    kept = {"PATH", "HOME", "LC_ALL", "TEXMFHOME", "LATEX"}
    got = tool_environment(given)
    problems = []
    if set(got) != kept:
        problems.append(f"kept {sorted(got)}, expected {sorted(kept)}")
    if got.get("PATH") != "/usr/bin":
        problems.append("PATH's value changed")
    return problems


def main() -> None:
    check_tools()
    failures = 0

    def report(ok: bool, label: str, problems: Iterable[str] = ()) -> None:
        nonlocal failures
        print(f"{'ok  ' if ok else 'FAIL'}  {label}")
        shown = list(problems)
        if shown:
            print(test_failure(TEST, f"{label}:\n" + quoted("\n".join(shown))) + "\n")
        failures += not ok

    with tempfile.TemporaryDirectory() as tmp:
        canary = secrets.token_hex(16)
        canary_file = Path(tmp) / "outside" / "canary.tex"
        canary_file.parent.mkdir()
        canary_file.write_text(f"\\errmessage{{LEAKED-{canary}}}\n", encoding="utf-8")
        marker = Path(tmp) / "outside" / "marker.tex"

        def fill(text: str) -> str:
            return text.replace("@CANARY@", canary_file.as_posix()).replace(
                "@MARKER@", marker.as_posix()
            )

        files = sorted((TESTS / "diagrams").glob("*.md"))
        if not files:
            report(False, "no test diagrams found in site/tests/diagrams/")
        for md in files:
            cases = list(blocks(md))
            if not cases:
                report(False, f"{md.name}: no ```{{.tikz}} blocks found")
                continue
            good = [(h, a, s) for h, a, s in cases if a.get("expect") == "build"]
            bad = [(h, a, s) for h, a, s in cases if a.get("expect") == "reject"]
            for h, a, s in cases:
                if a.get("expect") not in ("build", "reject", "harmless"):
                    report(
                        False,
                        f'{md.name}: block without expect="build", "reject" or '
                        '"harmless": ' + h.strip(),
                    )

            if good:
                body = "\n\n".join(f"```{{.tikz{h}}}\n{s}\n```" for h, _, s in good)
                code, messages, html, _ = run_page(md.name, body, fill)
                problems = (
                    [f"the build failed:\n{messages.strip()}"]
                    if code
                    else check_built(html, len(good))
                )
                report(
                    not problems,
                    f"{md.name}: {len(good)} diagram(s) build together",
                    problems,
                )

            for h, a, s in bad:
                label = f"{md.name}: {a.get('fig-alt', h.strip())}"
                problems = check_rejected(md.name, h, a, s, fill, canary, marker)
                report(not problems, label, problems)
            for h, a, s in cases:
                if a.get("expect") == "harmless":
                    label = f"{md.name}: {a.get('fig-alt', h.strip())}"
                    problems = check_harmless(md.name, h, s, fill, canary, marker)
                    report(not problems, label, problems)

    problems = check_tex_files()
    report(
        not problems,
        "the build names the TeX files and format TeX Live lacks",
        problems,
    )

    problems = check_environment()
    report(
        not problems,
        "Pandoc, LaTeX and dvisvgm get only the allowed environment",
        problems,
    )

    problems = check_bad_cache()
    report(not problems, "a cache folder that can't be created", problems)

    problems = check_time_limit()
    report(
        not problems,
        f"a diagram that never finishes is stopped after {LOOP_LIMIT:g} s",
        problems,
    )

    if failures:
        sys.exit(f"{failures} diagram test(s) failed.")
    print("all diagram tests passed")


if __name__ == "__main__":
    main()
