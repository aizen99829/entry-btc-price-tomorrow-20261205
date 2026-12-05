#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single short text to /output/entry.txt: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026, plus one sentence of reasoning.
"""

import os
import sys

# The call: one exact price, one sentence naming the concrete level
# and flow behind it. Authored for this entry, 7 Dec 00:00 UTC close.
CALL = "$45,100 \u2014 after the $42,000 flush liquidated $3.6B and RSI hit 14, dip buyers defend the low and push BTC back toward the $45,000 shelf where the pre-crash range sat."


def output_path():
    """Resolve where the entry text goes.

    The harness sets MAKEFUN_OUTPUT_DIR; the default is /output.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    """Print the call, then write it to the entry file.

    The gate requires 1-280 characters of UTF-8 text, so the call is
    kept to a single line with no trailing explanation.
    """
    text = CALL.strip()
    print(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    # Deterministic: the same call on every run, no network, no clock.
    sys.exit(main())
