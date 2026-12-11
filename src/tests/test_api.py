import pytest
from fastapi.testclient import TestClient

from textlens_api.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    expected = {"status": "healthy"}

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == expected


def test_analyzer_endpoint() -> None:
    expected = {
        "word_count": 1,
        "character_count": 5,
        "unique_words": 1,
        "average_word_length": 5.0,
        "top_words": {"hello": 1},
    }

    response = client.post("/analyze", json={"text": "hello"})

    assert response.status_code == 200
    assert response.json() == expected


@pytest.mark.parametrize(
    "payload, expected_status",
    [
        ({"text": "Hello"}, 200),
        ({"text": ""}, 200),
        ({"text": None}, 422),
        ({"text": 123}, 422),
        ({}, 422),
    ],
)
def test_analyze_request_validation(payload: dict, expected_status: int) -> None:

    response = client.post("/analyze", json=payload)

    assert response.status_code == expected_status
