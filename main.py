#!/usr/bin/env python3
"""Left on Read, One Sentence, 22 December.

One sentence: a worthy reply, a dead phone, and an answer aged
into archaeology. The whole entry is the one text below; it
stands alone with no title and no explanation after it.
"""
import os

# Second pass: one sentence only, so the charger hiding has to
# carry the middle; archaeology closes it without a second line.
TEXT = (
    "I saw it, composed a reply worthy of you, then my phone died, "
    "my charger hid, and by morning the answer had aged into "
    "archaeology."
)

# Entry cap is 240 characters including the newline.
assert len(TEXT) + 1 <= 240
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
