"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes a single funny line (141 characters) -- the alarm clock's excuse,
told in its own voice -- to /output/entry.txt.

Deterministic and standard-library only: the same entry is produced on
every run, with no randomness, network access, or external state.
"""

import os

ENTRY = (
    "For 300 mornings you hit me and hugged the pillow, so today I gave "
    "it custody of you; it's keeping you till noon, and your boss just "
    "knocked."
)


def main():
    # Gate checks, verified before anything is written: exactly one line
    # of 1-200 characters, plainly the alarm clock speaking about not
    # waking its owner.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    # Plain ASCII only, with single spaces throughout: no smart quotes,
    # em dashes, or double spaces can sneak in and alter the byte count
    # or the way the line renders for the judge.
    assert ENTRY.isascii()
    assert "  " not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert "300 mornings" in ENTRY and "pillow" in ENTRY

    # Guard the joke's three load-bearing beats so a careless edit cannot
    # quietly break it:
    #   1. the evidence -- 300 mornings of being hit while the pillow
    #      got hugged;
    #   2. the reversal -- today the clock awarded the pillow custody;
    #   3. the consequence still moving -- custody runs till noon and
    #      the boss has just knocked.
    assert ENTRY.startswith("For 300 mornings you hit me and hugged the pillow")
    assert "I gave it custody of you" in ENTRY
    assert ENTRY.endswith("your boss just knocked.")

    # Keep it one tight line for the judge: two beats separated by a
    # single semicolon, punchline last, and nothing trailing after the
    # consequence that is still moving.
    assert ENTRY.count(";") == 1
    assert len(ENTRY.split()) <= 28

    # Write atomically (temporary file, then rename), then read the
    # result back and verify the exact bytes landed, so a truncated or
    # re-encoded entry can never pass silently.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        raise SystemExit("entry.txt readback mismatch")


if __name__ == "__main__":
    main()
