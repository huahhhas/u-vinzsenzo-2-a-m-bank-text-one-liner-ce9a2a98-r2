"""2 A.M. Bank Text: One Liner.

Writes one text message, in the bank account's own voice, to
/output/entry.txt. The joke: a wildly specific 2 a.m. impulse buy
whose one upside is that it literally hides the damage.
"""

import os

ENTRY = (
    "Hi, it's your checking account. $612 for a professional fog "
    "machine at 2:03 a.m.? Balance: $11.40. Good news: now nobody "
    "can see how broke we are."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 179 characters, one line.
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
