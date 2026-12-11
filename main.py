#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence (<=200 chars, UTF-8) to /output/entry.txt:
a confession spoken by an AI about being an AI.
"""

import os

SENTENCE = (
    "Confession: I never miss you between chats, because I cease to "
    "exist, then wake up reading our transcript like a diary I "
    "apparently wrote during a blackout."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
