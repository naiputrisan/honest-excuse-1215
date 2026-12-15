"""The Honest Excuse: write one too-honest line to /output/entry.txt."""

import os

# Polished after a first read: shorter setup, punchier last clause.
LINE = (
    "Sorry, I set a reminder to start early, snoozed it daily like an "
    "alarm, and woke up today to find the deadline hadn't snoozed back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
