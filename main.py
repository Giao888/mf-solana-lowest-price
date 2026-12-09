"""SOL lowest-price prediction for the next 24 hours.

Entry for make.fun's "Prediction: Solana's Lowest Price in the Next 24
Hours" bounty. Writes one line -- a single predicted lowest SOL price
in USD plus a few words on why -- to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when the harness sets it).

Anchored to the live market at build time (Dec 9, 2026, ~09:50 CST):
SOL ~$59.95, up ~1.5% on the day but down ~17% over 7 days and ~31%
over 30 days. Recent daily lows: $58.58 (Dec 8), $58.94 (Dec 7),
$56.49 (Dec 6). The call: the slide from the Dec 6 high of $63
keeps grinding, so SOL retests -- and just breaks -- the Dec 8 low.
One exact number, one concrete level, no hedge.
"""

import os
import sys

# The call: $58.25, a retest that just breaks the Dec 8 low of $58.58
# after three straight days of lower lows. Bold enough to be checkable,
# close enough to the level to be a real read, not a lottery ticket.
CALL = (
    "SOL bottoms at $58.25 in the next 24 hours -- a retest of the "
    "Dec 8 low as the slide from $63 keeps grinding lower; the dip "
    "only becomes a buy below that floor."
)

MAX_CHARS = 180


def entry_text() -> str:
    """Return the one-line prediction, validated against the gate."""
    text = CALL.strip()
    if not text:
        raise ValueError("call must not be empty")
    if not text.strip():
        raise ValueError("call must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"call is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("call must be a single line")
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
