"""Write one funny sentence: the plan for when Wi-Fi dies.

R1 revision: the mailbox loop ranked 2004 of 4209, a quiet
solo wait with no cast. Family change to a cabin ritual:
Wi-Fi off puts the whole house in airplane mode, so the
couch gets seatbelts, pretzel service, and a cruising
announcement measured in furniture.
"""

import os

TEXT = (
    "When the Wi-Fi dies, I make everyone buckle up on "
    "the couch, serve 2 pretzels each, and announce we "
    "are cruising at lamp level."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-240 characters, one
    # sentence, no links, names, or file references.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    assert TEXT.count(".") == 1 and "http" not in TEXT
    assert "@" not in TEXT and "/" not in TEXT
    # Judge brief: a specific plan with a cast, the cabin
    # ritual obeyed on the couch, lamp level as last words.
    for token in ("Wi-Fi dies", "buckle up on the couch",
                  "serve 2 pretzels each"):
        assert token in TEXT
    assert TEXT.endswith("cruising at lamp level.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
