import pytest

from textlens_api.analyzer import (
    analyze_text,
    average_word_length,
    count_unique_words,
    count_words,
    get_top_words,
    tokenize_text,
)

# Busiess Logic test


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Hello World", ["hello", "world"]),
        ("Hello,World!", ["hello", "world"]),
        ("", []),
        ("!!!", []),
        ("  Hello   World  ", ["hello", "world"]),
        ("PYTHON", ["python"]),
    ],
)
def test_tokenize_text(text: str, expected: list[str]) -> None:
    result = tokenize_text(text)
    assert result == expected


@pytest.mark.parametrize(
    "words, expected",
    [
        (["hello", "world"], 2),
        (["python", "python"], 2),
        ([], 0),
    ],
)
def test_count_words(words: list[str], expected: int) -> None:
    assert count_words(words) == expected


@pytest.mark.parametrize(
    "words, expected",
    [
        (["hello", "world"], 2),
        (["python", "python"], 1),
        ([], 0),
    ],
)
def test_count_unique_words(words: list[str], expected: int) -> None:
    assert count_unique_words(words) == expected


@pytest.mark.parametrize(
    "words, expected",
    [
        (["hello", "world"], 5.0),
        (["python", "is", "great"], 4.33),
        ([], 0.0),
    ],
)
def test_average_word_length(words: list[str], expected: float) -> None:
    assert average_word_length(words) == expected


@pytest.mark.parametrize(
    "words, expected",
    [
        (
            [
                "hello",
                "world",
                "python",
                "Great",
                "python",
                "is",
                "the",
                "best",
                "language",
                "for",
                "ai",
                "in",
                "the",
                "world",
            ],
            {"python": 2, "world": 2, "the": 2},
        ),
        (["hello", "world"], {"hello": 1, "world": 1}),
    ],
)
def test_get_top_words(words: list[str], expected: dict[str, int]) -> None:
    assert get_top_words(words) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        (
            "Hello, World! i am vishvas",
            {
                "word_count": 5,
                "character_count": 26,
                "unique_words": 5,
                "average_word_length": 4.0,
                "top_words": {"hello": 1, "world": 1, "i": 1},
            },
        ),
        (
            "",
            {
                "word_count": 0,
                "character_count": 0,
                "unique_words": 0,
                "average_word_length": 0.0,
                "top_words": {},
            },
        ),
    ],
)
def test_text_analyzer(
    text: str, expected: dict[str, int | float | dict[str, int]]
) -> None:
    assert analyze_text(text) == expected
