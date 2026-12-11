from pydantic import BaseModel


class TextRequest(BaseModel):
    text: str


class TextResponse(BaseModel):
    word_count: int
    character_count: int
    unique_words: int
    average_word_length: float
    top_words: dict[str, int]
