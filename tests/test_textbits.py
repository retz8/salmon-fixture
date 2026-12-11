import pytest

from textbits import parse_duration, slugify


def test_slugify_joins_words_with_hyphens():
    assert slugify("Hello World") == "hello-world"


def test_slugify_drops_leading_punctuation():
    assert slugify("  -- Hello") == "hello"


def test_slugify_cuts_to_max_length():
    assert slugify("Hello World", max_length=5) == "hello"


def test_slugify_cut_drops_trailing_hyphen():
    assert slugify("Hello World", max_length=6) == "hello"


def test_slugify_drops_trailing_punctuation():
    assert slugify("Hello!") == "hello"


@pytest.mark.parametrize("text, seconds", [("90s", 90), ("2h", 7200), ("15m", 900)])
def test_parse_duration_single_unit(text, seconds):
    assert parse_duration(text) == seconds


@pytest.mark.parametrize("text, seconds", [("1h30m", 5400), ("2h15m30s", 8130)])
def test_parse_duration_compound(text, seconds):
    assert parse_duration(text) == seconds


def test_parse_duration_rejects_text():
    with pytest.raises(ValueError):
        parse_duration("soon")
