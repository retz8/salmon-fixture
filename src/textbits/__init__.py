"""Small text helpers: slugs, durations and word counts."""

import re

__all__ = ["slugify", "parse_duration", "word_count"]

_UNITS = {"h": 3600, "m": 60, "s": 1}


def slugify(text: str, max_length: int | None = None) -> str:
    """Turn text into a lowercase slug of letters, digits and hyphens,
    cut to max_length characters.

    >>> slugify("Hello World")
    'hello-world'
    """
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    if max_length is not None:
        slug = slug[:max_length].rstrip("-")
    return slug


def parse_duration(text: str) -> int:
    """Parse a duration such as "90s", "2h" or "1h30m" into seconds.

    >>> parse_duration("2h")
    7200
    """
    parts = re.findall(r"(\d+)([hms])", text.strip().lower())
    if not parts:
        raise ValueError(f"not a duration: {text!r}")
    total = 0
    for value, unit in parts:
        total += int(value) * _UNITS[unit]
    return total


def word_count(text: str) -> int:
    """Count the words in text.

    >>> word_count("one two three")
    3
    """
    return len(text.split())
