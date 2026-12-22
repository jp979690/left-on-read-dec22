#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse, 22 December.

One sentence: a worthy reply, a dead phone, and an answer aged into archaeology.
The whole entry is the one text below; it stands alone with no
title, no quotation marks and no explanation after it.
"""
import os

# Revision pass: trimmed an earlier draft that explained the
# joke; the line now lands its twist in the last beat and stops.
TEXT = 'I saw it, composed a reply worthy of you, then my phone died, my charger hid, and by morning the answer had aged into archaeology.'

# Entry cap is 240 characters including the newline.
assert len(TEXT) + 1 <= 240
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
