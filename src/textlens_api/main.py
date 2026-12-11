from fastapi import FastAPI

from textlens_api.analyzer import analyze_text
from textlens_api.schemas import TextRequest, TextResponse

app = FastAPI(title="TextLens API", version="1.0.0")


@app.get("/health")
def is_healthy() -> dict[str, str]:
    return {"status": "healthy"}


@app.post("/analyze", response_model=TextResponse)
def analyze_texts(request: TextRequest) -> dict[str, int | float | dict[str, int]]:
    return analyze_text(request.text)
