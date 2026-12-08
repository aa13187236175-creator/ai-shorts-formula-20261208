#!/usr/bin/env python3
"""Write the AI Shorts formula: hook the payoff, caption one idea per line, retain every beat.

A compact, repeatable formula applied beat by beat to the example
Short — “I Let My AI Farm a Testnet While I Slept”: the hook template
for the first two seconds, the caption system, the retention beat map,
and the tool chain. The entry is assembled from short fragments and
checked against the sealed scorer's gate before anything is written,
so a bad build fails loudly here instead of silently scoring zero.

Gate: /output/entry.txt must hold UTF-8 text of 1 to 280 characters
that is not only white space. This entry is 274 characters.
"""

import os
import sys

# Short fragments, one idea each, joined into the single entry line.
FRAGMENTS = [
    "HOOK 0-2s: alarm 06:00, balance moved overnight — “my AI farmed a ",
    "testnet while I slept.” CAPTIONS: one idea per line, numbers in ",
    "yellow. RETENTION: re-hook 02:00, 03:30, 05:00; the one failure at 20s; ",
    "payoff loops back. CapCut 9:16; cut any second that earns nothing."
]

LIMIT = 280


def build_entry() -> str:
    """Join the fragments into the final entry text."""
    return " ".join(part.strip() for part in FRAGMENTS)


def check_entry(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")


def write_entry(text: str, out_dir: str) -> str:
    """Write text to entry.txt inside out_dir and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    try:
        text = build_entry()
        check_entry(text)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(text, out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
