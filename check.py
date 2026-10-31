#!/usr/bin/env python3
# Part of the APK.audio project — http://APK.audio — made by Anthony Kuzub
# MIT Licence. Full text in LICENSE at the root.
"""Check index.html against the house rules and the stacks it quotes.

    python3 check.py        exit 0 = clean, 1 = a rule broken or a value drifted

1. House rules. No card may tell an operator to run a command that removes
   the protected broker (Broker-Mosquitto) or deletes named volumes:
   `docker rm -f $(docker ps -aq)`, any prune with `--volumes`,
   `docker volume prune`, or `kill` on the broker port 1883.
   Lines that start with `# NEVER` are the page warning against them, and are
   allowed.
2. Rig values. Every element carrying `data-source` (a compose file, relative
   to the monorepo root) and `data-expect` (a literal that file must contain)
   is checked against that file, so a moved port shows up here instead of on
   the page. Outside the monorepo (a standalone clone) this part is skipped
   and says so.
No dependencies beyond the standard library.
"""
import html
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PAGE = HERE / "index.html"

FORBIDDEN = [
    (re.compile(r"docker\s+rm\s+-f\s+\$\(\s*docker\s+ps\s+-a?q"), "removes every container, the protected broker included"),
    (re.compile(r"prune\b[^\n]*--volumes"), "deletes named volumes (the rig's state)"),
    (re.compile(r"docker\s+volume\s+prune"), "deletes named volumes (the rig's state)"),
    (re.compile(r"kill\b[^\n]*-i\s*:?\s*1883"), "kills the protected broker's port"),
]


def monorepo_root(start):
    for parent in [start, *start.parents]:
        if (parent / "PODS").is_dir() and (parent / ".gitmodules").is_file():
            return parent
    return None


def main():
    text = PAGE.read_text(encoding="utf-8")
    failures = []

    plain = html.unescape(re.sub(r"<[^>]+>", "", text))
    for number, line in enumerate(plain.splitlines(), 1):
        if line.strip().startswith("# NEVER") or line.strip().startswith("# docker volume prune"):
            continue
        for pattern, why in FORBIDDEN:
            if pattern.search(line):
                failures.append(f"house rule: `{line.strip()}` {why}")

    root = monorepo_root(HERE)
    sourced = re.findall(r'data-source="([^"]+)"\s+data-expect="([^"]+)"', text)
    if not sourced:
        failures.append("no data-source/data-expect values found; the rig values are unmarked")
    if root is None:
        print(f"rig values: skipped ({len(sourced)} marked) — not inside the APK.audio monorepo")
    else:
        for source, expect in sourced:
            expect = html.unescape(expect)
            path = root / source
            if not path.is_file():
                failures.append(f"rig value: {source} does not exist")
            elif expect not in path.read_text(encoding="utf-8"):
                failures.append(f"rig value: {source} no longer contains {expect!r}")
        print(f"rig values: {len(sourced)} checked against the compose files")

    for failure in failures:
        print("FAIL", failure)
    if failures:
        return 1
    print("OK index.html follows the house rules")
    return 0


if __name__ == "__main__":
    sys.exit(main())
