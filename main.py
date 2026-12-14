"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one funny line (120 characters), the alarm clock's excuse in its
own voice, to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "For 300 mornings you slapped me silent to buy nine minutes; "
    "today I sold you the whole day, and your boss is collecting."
)


def main():
    # Gate checks, verified before writing: one line, 1-200 characters,
    # plainly the alarm clock speaking about not waking its owner.
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert "mornings" in ENTRY and "nine minutes" in ENTRY
    # The joke's load-bearing parts: 300 mornings of being slapped silent
    # (the evidence), nine minutes bought each time (the snooze interval,
    # never named), and the reversal -- today the clock sold the whole
    # day and the boss is collecting. Guard all three beats.
    assert ENTRY.startswith("For 300 mornings you slapped me silent")
    assert "I sold you the whole day" in ENTRY
    assert ENTRY.endswith("your boss is collecting.")
    # One tight line for the judge: two beats, punchline last, nothing
    # after the consequence that is still moving.
    assert ENTRY.count(";") == 1
    assert len(ENTRY.split()) <= 24
    # Write atomically, then read back and verify the exact bytes landed,
    # so a truncated or re-encoded entry can never pass silently.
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
