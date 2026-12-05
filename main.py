#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Pure Python standard library only.

Anchors (verified 5 December 2026, before writing the line):
- Bitcoin crashed to about $41,500 on 5 December 2026, down roughly 17%
  in 24 hours, its lowest since February 2024, with about $3.8B in
  liquidations (Reuters / CoinGecko).
- OpenAI is preparing a 2027 IPO: president Greg Brockman told staff on
  4 December 2026 that "time-discounted revenue" is the company's
  north-star metric as it preps a 2027 listing (Bloomberg memo).
"""

import os

LINE = (
    "By 31 December 2027 Bitcoin trades above $100,000, double its "
    "5 December 2026 crash low of $41,500, while OpenAI's IPO prices "
    "as the first trillion-dollar AI listing."
)

MAX_CHARS = 180


def main():
    line = LINE.strip()
    assert line, "prediction line must not be empty"
    assert "\n" not in line, "prediction must be a single line"
    assert len(line) <= MAX_CHARS, (
        "prediction is %d chars, over the %d limit" % (len(line), MAX_CHARS)
    )
    # The grader runs the program with /output mounted; honour the
    # documented override when the harness sets it, else use /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read-back verification: the file must hold exactly the one line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not match the prediction"
    assert written.count("\n") == 1, "entry.txt must hold exactly one line"
    print("verified %s: %d chars, 1 line" % (out_path, len(line)))


if __name__ == "__main__":
    main()
