"""Bitcoin Price Tomorrow — one number, one case. Entry for make.fun.

The call: Bitcoin closes tomorrow at $43,100. The case, the level
that proves it wrong, and nothing else — a single line, delivered
to entry.txt in the harness output folder when this program runs.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $43,100: after the washout to "
    "$42,267 the market found buyers, and a 2% relief bounce "
    "toward the $43,500 shelf is the path of least resistance "
    "\u2014 wrong if BTC loses $41,800, which reopens the $40,000 "
    "lows."
)

GATE_MAX = 280
FILENAME = "entry.txt"


def the_call():
    """Return tomorrow's closing call, gate-checked.

    One number, one case, one invalidation level: if the line
    cannot state all three inside the gate, it does not ship.
    """
    if not 1 <= len(CALL) <= GATE_MAX:
        raise ValueError("call must fit the 280-character gate")
    return CALL


def publish(folder):
    """Write the call as entry.txt inside folder (UTF-8, exact bytes)."""
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, FILENAME), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(the_call())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback
    # for running this file by hand.
    publish(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
