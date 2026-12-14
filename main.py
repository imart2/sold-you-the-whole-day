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
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
