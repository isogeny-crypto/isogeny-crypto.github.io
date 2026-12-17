"""Check the links that leave the wiki: in the built site (docs/, or the folder
given), and in the guides and GitHub templates (GUIDES).

  make check-external        (after make build; not part of make test)
  python3 site/tools/check_external.py docs --report links.md

Links rot: the home page and the bibliography link to many outside sites, and
the guides to outside documentation, which moves. In the guides, a link is any
http(s) address in the text, except examples to fill in (SKIP). This visits
each distinct http(s) link once (a HEAD request, then GET if HEAD
gets an error, since some sites answer HEAD wrongly), following redirects,
and sorts the answers:

  dead            404 or 410, a site name that doesn't resolve, or a refused
                  connection: the link needs fixing. The check fails.
  could not check 401, 403, 429, 5xx, timeouts and other errors: many sites
                  (video sites, publishers, sites behind Cloudflare) refuse
                  automated visits, so these are listed for a person to try,
                  and the check does not fail on them.

It prints a Markdown report, each link with where it is (a page's source, or a
guide's file and line), which CI's
monthly job (.github/workflows/links.yml) opens as one issue. Requests to one
site go one at a time, a second apart; several sites are visited at once. The
User-Agent names no person. It needs the network, so `make test` doesn't run it.

Python standard library only. Written from scratch for the wiki.
"""

import argparse
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

# A link's verdict, "ok", "dead" or "unchecked", and the reason.
Result = tuple[str, str]

USER_AGENT = "Mozilla/5.0 (compatible; wiki-link-check)"
DEAD_STATUS = {404, 410}

# The guides and templates whose links are checked, as globs from the root.
GUIDES = (
    "README.md",
    "CONTRIBUTING.md",
    "STYLE.md",
    "MAINTAINING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    "site/README.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/*.yml",
)
# An address ends at a space, a bracket, a quote or a backtick (one character
# class, so linear time); then trailing punctuation is dropped.
URL = re.compile(r"https?://[^\s<>()\[\]{}\"'`|\\]+")
TRAILING = ".,;:!?*_"
# Examples for the reader to fill in, and the local preview.
SKIP = ("YOUR-", "YYYY", "NNNN", "localhost", "127.0.0.1")


class Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        href = dict(attrs).get("href")
        if tag == "a" and href and urlsplit(href).scheme in ("http", "https"):
            self.links.append(urldefrag(href)[0])


def external_links(site: Path) -> dict[str, list[str]]:
    """{url: [the source of each page it is on]}."""
    from wiki import source_of

    found: defaultdict[str, list[str]] = defaultdict(list)
    for page in sorted(Path(site).rglob("*.html")):
        parser = Links()
        parser.feed(page.read_text(encoding="utf-8"))
        rel = page.relative_to(site).as_posix()
        for url in dict.fromkeys(parser.links):
            found[url].append(source_of(rel))
    return dict(found)


def guide_links(
    root: Path, globs: tuple[str, ...] = GUIDES, skip: tuple[str, ...] = SKIP
) -> dict[str, list[str]]:
    """{url: ["file:line", ...]} for the http(s) addresses in the guides."""
    found: defaultdict[str, list[str]] = defaultdict(list)
    files = sorted({f for g in globs for f in root.glob(g) if f.is_file()})
    for f in files:
        rel = f.relative_to(root).as_posix()
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for m in URL.finditer(line):
                url = urldefrag(m.group().rstrip(TRAILING))[0]
                if not any(s in url for s in skip):
                    found[url].append(f"{rel}:{n}")
    return dict(found)


def merged(*parts: dict[str, list[str]]) -> dict[str, list[str]]:
    """The union of several {url: [where]} maps."""
    found: defaultdict[str, list[str]] = defaultdict(list)
    for part in parts:
        for url, where in part.items():
            found[url] += where
    return dict(found)


def request(url: str, method: str, timeout: float) -> int:
    req = urllib.request.Request(
        url, method=method, headers={"User-Agent": USER_AGENT, "Accept": "*/*"}
    )
    # Only http(s): Links keeps no other link, and urllib follows no redirect
    # to file:.
    with urllib.request.urlopen(req, timeout=timeout) as r:  # nosec B310
        if method == "GET":
            r.read(1024)
        status: int = r.status
        return status


def visit(url: str, timeout: float) -> Result:
    """("ok" | "dead" | "unchecked", reason)."""
    try:
        try:
            status = request(url, "HEAD", timeout)
        except urllib.error.HTTPError:
            # Some sites refuse HEAD, or answer it wrongly: GET decides.
            status = request(url, "GET", timeout)
        return "ok", str(status)
    except urllib.error.HTTPError as e:
        return ("dead" if e.code in DEAD_STATUS else "unchecked"), f"HTTP {e.code}"
    except urllib.error.URLError as e:
        reason = e.reason
        if isinstance(reason, socket.gaierror):
            return "dead", "the site's name doesn't resolve"
        if isinstance(reason, ConnectionRefusedError):
            return "dead", "the connection was refused"
        if isinstance(reason, (TimeoutError, socket.timeout)):
            return "unchecked", "timed out"
        return "unchecked", str(reason)[:80]
    except (TimeoutError, socket.timeout):
        return "unchecked", "timed out"
    except (ConnectionError, OSError, ValueError) as e:
        return "unchecked", str(e)[:80]


def check(
    links: dict[str, list[str]],
    timeout: float = 20.0,
    delay: float = 1.0,
    workers: int = 8,
) -> dict[str, Result]:
    """{url: (verdict, reason)}, visiting each site's links one at a time."""
    by_host: defaultdict[str, list[str]] = defaultdict(list)
    for url in links:
        by_host[urlsplit(url).netloc.lower()].append(url)
    results: dict[str, Result] = {}

    def one_host(urls: list[str]) -> None:
        for i, url in enumerate(urls):
            if i:
                time.sleep(delay)
            results[url] = visit(url, timeout)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one_host, by_host.values()))
    return results


def report(links: dict[str, list[str]], results: dict[str, Result]) -> tuple[str, bool]:
    """The report (the link job's issue): each link as a message on each place
    that has it, dead ones as errors, those not checked as warnings."""
    from wiki import Problem, message, show

    dead = sorted(u for u, (v, _) in results.items() if v == "dead")
    unchecked = sorted(u for u, (v, _) in results.items() if v == "unchecked")
    lines = [
        f"Checked {len(results)} external links: {len(dead)} dead, "
        f"{len(unchecked)} could not be checked.",
        "",
    ]
    for title, urls, warn in (
        ("Dead links", dead, False),
        ("Could not check", unchecked, True),
    ):
        if not urls:
            continue
        found = []
        for u in urls:
            reason = results[u][1]
            problem = (
                Problem(
                    f"the link {u} could not be checked ({reason}): the site refused "
                    "or didn't answer an automated visit.",
                    "open it in a browser: if it works, nothing needs doing.",
                )
                if warn
                else Problem(
                    f"the link {u} is dead ({reason}).",
                    "find the new address, or a copy (for example on the Internet "
                    "Archive), and change the link.",
                )
            )
            found += [message(where, problem, warn) for where in links[u]]
        lines += [f"## {title}", "", "```text", show(found), "```", ""]
    return "\n".join(lines), bool(dead)


def main() -> None:
    from wiki import ROOT

    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    ap.add_argument("site", nargs="?", default=str(ROOT / "docs"))
    ap.add_argument("--report", help="also write the report to this file")
    args = ap.parse_args()
    if not (Path(args.site) / "index.html").exists():
        from wiki import Problem, message

        sys.exit(
            message(
                "check_external",
                Problem(
                    f"there is no built site in {args.site}.", "run `make build` first."
                ),
            )
        )
    links = merged(external_links(Path(args.site)), guide_links(ROOT))
    text, failed = report(links, check(links))
    print(text)
    if args.report:
        Path(args.report).write_text(text + "\n", encoding="utf-8")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
