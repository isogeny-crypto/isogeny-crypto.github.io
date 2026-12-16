"""Report possible misspellings in the pages, as advice for the reviewer.

  python3 site/tools/spell_pages.py CODESPELL [codespell's options] FILE ...
      (make lint-code runs it on index.md and schemes/)

Runs codespell on the pages and prints each finding as a warning, saying
where and what (wiki.message), so that CI's Summary page lists it under
Warnings. It never fails on a finding: contributors are not held to a
spelling check. It fails only if codespell can't be run.

Python standard library only. Written from scratch for the wiki.
"""

import re
import subprocess
import sys
from typing import NoReturn

from wiki import Problem, message, show

# codespell's finding: "index.md:12: WORD ==> SUGGESTION"
FINDING = re.compile(r"(.+?:\d+): (.+?) ==> (.+)")


def fail(error: str, fix: str) -> NoReturn:
    sys.exit(message("spell_pages", Problem(error, fix)))


def main() -> None:
    if len(sys.argv) < 2:
        fail(
            "it needs codespell's command.",
            "run it as: spell_pages.py CODESPELL [options] FILE ...",
        )
    try:
        run = subprocess.run(
            sys.argv[1:], capture_output=True, encoding="utf-8", check=False
        )
    except OSError as e:
        fail(
            f"{sys.argv[1]} can't be run: {e}",
            "install codespell (it is in DEBIAN_PACKAGES_CODE, in the Makefile).",
        )
    # codespell exits 65 when it finds something, 0 when it doesn't.
    if run.returncode not in (0, 65):
        fail(
            f"{sys.argv[1]} failed:\n{run.stderr.strip()}",
            "the lines above are codespell's own: they say what went wrong.",
        )
    findings = [line for line in run.stdout.splitlines() if line.strip()]
    warnings = []
    for line in findings:
        m = FINDING.fullmatch(line.strip())
        where, word, better = m.groups() if m else ("pages", line.strip(), "?")
        warnings.append(
            message(
                where,
                Problem(
                    f"'{word}' may be misspelled: codespell suggests '{better}'.",
                    "correct it if it is a typo, and otherwise leave it: this is "
                    "for the reviewer, and never fails the checks.",
                ),
                warn=True,
            )
        )
    if warnings:
        print(show(warnings) + "\n")
    print(f"spell_pages: {len(findings)} possible misspelling(s) in the pages.")


if __name__ == "__main__":
    main()
