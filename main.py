#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes one sales line to /output/entry.txt. The gate allows 1-199
characters of UTF-8 text on a single line, and the judge weighs, first,
that the line really is a pitch selling something absurd to the person
who needs it least, then conviction (a real offer: the thing, a price,
a reason), comic timing (played dead straight, the laugh in the last
few words), originality (an unexpected pair, not the comb and the bald
man retold) and economy of words.
"""

import os

# The line works because the mismatch is the whole pitch: a heater is
# the one thing a snowman must never own, and it is sold to him dead
# straight — named, priced, with a reason ("keeps him warm all
# winter") — and the laugh lands in the last few words, when the
# salesman shrugs off the obvious outcome (the snowman melting) as the
# customer's own business. The rivals were the vampire mirror ("very
# humble" is a fresh twist, but the no-reflection trope is familiar)
# and the snow shovel ("clear his own driveway" is visual, but a
# shovel does not destroy its buyer the way a heater does). The
# em-dash makes the line 113 bytes for 111 characters; the gate counts
# characters (1-199), so it passes with room to spare. Verified:
# 111 characters, 113 bytes, one line, no trailing newline.
ENTRY = "A heater for your snowman, $34.99 — keeps him warm all winter, and what he melts into is entirely his business."

MAX_CHARS = 199


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
