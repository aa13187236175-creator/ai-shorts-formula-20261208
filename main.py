#!/usr/bin/env python3
"""Write a compact, repeatable formula for AI Shorts to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no randomness.

Gate: the sealed scorer wants /output/entry.txt as UTF-8 text of 1 to
280 characters, not only white space; this line is 274 characters.
"""

import os

LINE = (
    "HOOK (0–1s): promise the payoff, not the premise. CAPTION: one line per "
    "beat, keywords on screen before they’re spoken. RETENTION: a new visual "
    "or claim every 3s, a loop-back in the final second so replays feel like "
    "the start. Cut anything that doesn’t earn the next second."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
