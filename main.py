#!/usr/bin/env python3
"""Write one short excuse text for the make.fun competition.

Scenario: a worker wakes up two hours late and fires off one text
to their boss. The twist is wearable tech with misplaced confidence:
the smartwatch treated deep sleep as a meeting, declined the alarm
on the sleeper's behalf, and then praised the recovery it caused.

Rules honoured here: one message, addressed to the boss, under
25 words, and between 1 and 180 characters of UTF-8 text.
"""

import os

MESSAGE = (
    "Boss, sorry—I'm two hours late. My smartwatch logged deep sleep as a "
    "meeting, declined my alarm, and congratulated my recovery. "
    "Online now, tragically."
)

MAX_WORDS = 24
MAX_CHARS = 180


def validate(message):
    """Check the gate limits before anything is written."""
    words = message.split()
    assert message.strip(), "message must not be blank"
    assert 1 <= len(message) <= MAX_CHARS, f"{len(message)} chars"
    assert len(words) <= MAX_WORDS, f"{len(words)} words"
    assert message.startswith("Boss"), "must address the boss"
    assert "two hours late" in message, "must name the lateness"
    return len(words)


def output_path():
    """The grader reads /output/entry.txt; fall back locally if needed."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    word_count = validate(MESSAGE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    print(f"wrote {path}: {word_count} words, {len(MESSAGE)} chars")
    print(MESSAGE)


if __name__ == "__main__":
    main()
