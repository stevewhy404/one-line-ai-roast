#!/usr/bin/env python3
"""Print a one-line roast of an AI assistant.

The roast is a single line of at most 140 characters, as the
competition requires; the guard in main() keeps it honest if the
wording is ever tweaked.
"""

ROAST = (
    "My AI is so confidently wrong, its apology has better "
    "reviews than its answers."
)


def main() -> None:
    assert "\n" not in ROAST, "roast must stay on one line"
    assert len(ROAST) <= 140, "roast must fit the 140-character limit"
    print(ROAST)


if __name__ == "__main__":
    main()
