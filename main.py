"""Entry for make.fun: The Moon Finally Answers Back.

Slug: u-mang-the-moon-finally-answers-back-781a7ec1
Reward: $2 in USDC. Deadline: Sat 28 Nov 2026, 13:50 WIB.
Rule: one line, between 1 and 240 characters.

The program prints the Moon's comeback and saves the same line to
/output/entry.txt (set ENTRY_OUTPUT to choose another path while
testing locally). It needs only the standard library, makes no
network calls, and always produces the same output.
"""

import os
from pathlib import Path

# The entry itself: 80 characters, 17 words, one line.
MOON_LINE = "I heard every wish. Most of you wished for Wi-Fi. I am the Moon, not IT support."


def entry_path() -> Path:
    """Where the entry text goes; ENTRY_OUTPUT overrides the default."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    print(MOON_LINE)
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MOON_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
