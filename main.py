import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "Dear boss: I rang at 6:00, 6:09 and 6:18. "
    "He snoozed me every time, then blamed the snooze button "
    "\u2014 which, for the record, cannot press itself."
)


def main():
    # Gate, same as the sealed scorer: UTF-8 text, 1 to 200 characters,
    # not only white space. Refuse to write an entry that would fail it.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text, "entry must not be only white space"
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
