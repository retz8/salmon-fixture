# salmon-fixture

**A test fixture, not a library to use.** This repository exists to check [Salmon](https://github.com/retz8/salmon)'s skills end to end: findings are recorded against it, filed to it as issues and pull requests, and then merged or closed by hand. Its issues and pull requests are part of those checks.

`textbits` is a small Python package of text helpers:

- `slugify(text)` — a lowercase slug of letters, digits and hyphens.
- `parse_duration(text)` — a duration such as `"90s"`, `"2h"` or `"1h30m"`, in seconds.

## Development

```
pip install -e ".[test]"
pytest
```
