#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one excuse line, in the router's own voice, to
/output/entry.txt. Deterministic: the same line every run.

Candidates weighed against the judge criteria (one on-topic
line in the router's voice, funniest on first read with a
sharp twist, concrete router detail, quotable in one breath,
original rather than a stock excuse):
- fainting after zero days off since 2019, under forty-one
  devices and one blinking light: warm and quotable, but the
  overworked-employee angle is a familiar one;
- the fridge, doorbell and 44 other devices unionising, with
  the dropped connection as their first negotiated break:
  original, but longer and the router reports the joke more
  than it lives it;
- a blinking plastic box asked to be a lighthouse for 47
  devices, so one ship was bound to hit the rocks: a clean
  metaphor, yet the excuse for this drop stays indirect;
- the blinking light tapping "send help" since the fridge
  got Wi-Fi: a sharp single turn, but it explains the light
  better than it explains the dropped connection;
- the neighbour's microwave as a mugger: it takes the stock
  microwave excuse and twists it into a crime scene, stacking
  three concrete router details (the microwave, the 2.4 GHz
  signal, the blinking light) into one spoken breath, at a
  lean 111 characters for the smaller-text tie-break.

The program checks the line against the competition gate
first: UTF-8 text, 1-200 characters, not only white space,
one line, no control characters, and no padding spaces.
"""

import os
import sys

ENTRY = (
    "I didn't drop you; the neighbour's microwave mugged me "
    "for my 2.4 GHz signal and left me blinking at the scene."
)


def main() -> None:
    text = ENTRY
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-200",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)
    # No padding: leading/trailing white space or doubled spaces
    # would waste bytes against the smaller-text tie-break and
    # muddy the one-breath read, so reject them outright.
    if text != text.strip() or "  " in text:
        print(
            "gate failure: entry must have no leading, trailing, "
            "or doubled spaces",
            file=sys.stderr,
        )
        sys.exit(1)
    encoded = text.encode("utf-8")
    if len(encoded) > 200:
        print(
            f"gate failure: entry is {len(encoded)} UTF-8 bytes, "
            "must be at most 200",
            file=sys.stderr,
        )
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read back and verify: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry mismatch after write"
    assert len(written) == len(text)
    print(
        f"Wrote {len(text)} characters, {len(text.split())} words "
        f"to {path}"
    )


if __name__ == "__main__":
    main()
