import re
from collections import Counter


def tokenize_text(text: str) -> list[str]:
    words = text.lower()
    cleaned_text = re.sub(r"[^\w\s]", " ", words)
    words = cleaned_text.split()
    return words


def count_words(words: list[str]) -> int:
    return len(words)


def count_unique_words(words: list[str]) -> int:
    return len(set(words))


def average_word_length(words: list[str]) -> float:
    if not words:
        return 0.0
    total_length = sum(len(word) for word in words)
    return round(total_length / len(words), 2)


def get_top_words(words: list[str]) -> dict[str, int]:
    frequency = Counter(words)
    top_words = frequency.most_common(3)
    return dict(top_words)


def analyze_text(text: str) -> dict[str, int | float | dict[str, int]]:
    words = tokenize_text(text)

    return {
        "word_count": count_words(words),
        "character_count": len(text),
        "unique_words": count_unique_words(words),
        "average_word_length": average_word_length(words),
        "top_words": get_top_words(words),
    }
