#!/usr/bin/env python3
"""make.fun entry: "The Microwave's Best Excuse" (Account B / Slothana).

Writes a single one-line excuse from a microwave that stopped heating
the food but keeps spinning, to /output/entry.txt.

The line is a fixed, hand-written string, picked from five drafted
candidates by pairwise comparison against the judge brief: the
heating element called in sick, so the microwave's only remaining
job is a spin class for the leftovers. Deadpan, first-person
appliance voice, one sentence, kitchen friendly.

Gate (per RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only white space. The program checks
those limits itself before writing, and refuses to write an
entry that would fail the gate. Deterministic: no network
access, no external files, no input, same bytes every run.
"""

import os
import sys

LINE = (
    "My heating element called in sick, so I did the only job "
    "I had left: I gave your leftovers a spin class, towel included."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 280


def check_gate(entry: str) -> str | None:
    """Return an error message if entry violates the gate, else None."""
    if not entry or not entry.strip():
        return "entry is empty or only whitespace"
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not valid UTF-8 text"
    if len(entry) > MAX_CHARS:
        return f"entry is {len(entry)} characters, over the {MAX_CHARS} cap"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if entry.count(".") != 1 or not entry.endswith("."):
        return "entry must be exactly one sentence"
    return None


def main() -> int:
    problem = check_gate(LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == LINE, "written output differs from the entry"
    assert 1 <= len(written) <= MAX_CHARS
    assert written.strip()
    print(f"Wrote {OUTPUT_PATH} ({len(written)} characters):")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
