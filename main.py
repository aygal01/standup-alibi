#!/usr/bin/env python3
"""Standup Alibi Sprint — prints one funny alibi for missing standup.

Standard library only, no network, no file reads, fully deterministic:
every run prints the exact same single line.
"""

MAX_CHARS = 150

ALIBI = (
    "Sorry I missed standup - my laptop updated itself into a new "
    "timezone and my coffee machine filed for early retirement."
)


def fit(line: str, limit: int = MAX_CHARS) -> str:
    """Collapse whitespace and trim a line to at most `limit` chars."""
    collapsed = " ".join(line.split())
    if len(collapsed) <= limit:
        return collapsed
    return collapsed[:limit].rstrip()


def alibi() -> str:
    """Return the alibi, trimmed to the competition's length limit."""
    return fit(ALIBI)


def main() -> None:
    print(alibi())


if __name__ == "__main__":
    main()
