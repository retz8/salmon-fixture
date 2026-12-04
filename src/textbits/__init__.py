"""Small text helpers: slugs and durations."""

import re

__all__ = ["slugify", "parse_duration"]

_UNITS = {"h": 3600, "m": 60, "s": 1}


def slugify(text: str) -> str:
    """Turn text into a lowercase slug of letters, digits and hyphens.

    >>> slugify("Hello World")
    'hello-world'
    """
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower())
    return slug.lstrip("-")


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
