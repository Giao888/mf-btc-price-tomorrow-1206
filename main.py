"""Entry for make.fun's 'Bitcoin Closes Tomorrow at $43,100'.

The whole entry is the single line in TEXT below: one committed call on
where Bitcoin closes tomorrow after the washout to $42,267 — a 2%
relief bounce toward the $43,500 shelf, voided below $41,800.
"""

import os

TEXT = (
    "Bitcoin closes tomorrow at $43,100: after the washout to $42,267 "
    "the market found buyers, and a 2% relief bounce toward the $43,500 "
    "shelf is the path of least resistance \u2014 wrong if BTC loses "
    "$41,800, which reopens the $40,000 lows."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 280


def entry_text():
    """Return the entry line exactly as it should be read by the judges."""
    return TEXT


def write_entry(directory):
    """Write the entry line into a fresh entry.txt inside directory."""
    text = entry_text()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at the folder it reads back;
    # /output is only the local fallback for running the file by hand.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_entry(out)


if __name__ == "__main__":
    main()
