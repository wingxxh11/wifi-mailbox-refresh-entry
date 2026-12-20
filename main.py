"""Write one funny sentence: the plan for when Wi-Fi dies.

The checking habit outlives the connection. Refreshing an
inbox just moves house, from the screen to the street: the
mailbox is the only inbox left that still loads, by hand,
every fifteen minutes, and its payout is coupons.
"""

import os

TEXT = (
    "When the Wi-Fi dies, I check the mailbox every 15 "
    "minutes, refreshing the only inbox left that loads "
    "by hand and pays out in coupons."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-240 characters, one
    # sentence, no links, names, or file references.
    assert 90 <= len(TEXT.encode("utf-8")) <= 160
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    assert TEXT.count(".") == 1 and "http" not in TEXT
    assert "@" not in TEXT and "/" not in TEXT
    # Judge brief: a specific plan, the refresh loop moved
    # to the physical mailbox, coupons as the last word.
    for token in ("Wi-Fi dies", "mailbox every 15 minutes",
                  "refreshing the only inbox left"):
        assert token in TEXT
    assert TEXT.endswith("pays out in coupons.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
