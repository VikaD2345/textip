from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
import re

app = FastAPI()

feedbacks = []

class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_banned_words(cls, value: str) -> str:
        banned = ["кринж", "рофл", "вайб"]
        value_lower = value.lower()
        for word in banned:
            if re.search(rf"\b{word}", value_lower):
                raise ValueError("Использование недопустимых слов")
        return value

@app.post("/feedback")
async def submit_feedback(feedback: Feedback):
    feedbacks.append({"name": feedback.name, "message": feedback.message})
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
