"""One Line, No Mercy: Roast Your Codebase.

Entry program for make.fun competition
u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.

Writes a single original one-line roast (<=180 characters, one
sentence, no trailing newline) to /output/entry.txt.

Stdlib only, deterministic, no network.
"""

import os

ROAST = (
    "Your 3,000-line utils file still carries a TODO from 2019 "
    "marked urgent, and its bare except has swallowed more bugs "
    "than your tests ever found."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the roast, leaving a harness-written file untouched."""
    # Gate: entry.txt must be 1-180 characters, a single line.
    assert 1 <= len(ROAST) <= 180, "roast must fit the 180-char gate"
    assert "\n" not in ROAST, "roast must be one line"
    try:
        if os.path.exists(OUTPUT_PATH):
            with open(OUTPUT_PATH, "r", encoding="utf-8") as existing:
                if existing.read().strip():
                    return
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ROAST)
    except OSError:
        return


if __name__ == "__main__":
    main()
