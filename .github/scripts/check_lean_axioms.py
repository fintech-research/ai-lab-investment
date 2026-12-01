"""Fail unless each theorem depends only on Lean's standard axioms.

Reads the output of ``#print axioms <name>`` for every name given on the
command line (from stdin) and exits with status 1 if a name has no report
or if any of them depends on an axiom other than ``propext``,
``Classical.choice`` and ``Quot.sound`` (``sorryAx`` included).

Usage (from ``lean/``)::

    { echo "import AILabProofs"; echo "#print axioms AILab.foo"; } \
        | lake env lean --stdin | python3 ../.github/scripts/check_lean_axioms.py \
        AILab.foo
"""

import re
import sys

STANDARD = {"propext", "Classical.choice", "Quot.sound"}

DEPENDS = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]", re.DOTALL)
NONE = re.compile(r"'([^']+)' does not depend on any axioms")


def main(names: list[str]) -> int:
    text = sys.stdin.read()
    sys.stdout.write(text)
    found: dict[str, set[str]] = {}
    for name, axioms in DEPENDS.findall(text):
        found[name] = {a.strip() for a in axioms.split(",") if a.strip()}
    for name in NONE.findall(text):
        found[name] = set()
    status = 0
    for name in names:
        if name not in found:
            print(f"::error::no '#print axioms' report for {name}")
            status = 1
            continue
        extra = sorted(found[name] - STANDARD)
        if extra:
            print(f"::error::{name} depends on non-standard axioms: {extra}")
            status = 1
    if status == 0:
        print(f"{len(names)} theorems depend only on {sorted(STANDARD)}.")
    return status


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: check_lean_axioms.py NAME [NAME ...]")
    sys.exit(main(sys.argv[1:]))
