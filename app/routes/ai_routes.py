from fastapi import APIRouter
from app.models.request_models import QuestionRequest
from app.services.ai_service import ask_claude

router = APIRouter()


@router.post("/ask-ai")
def ask_ai(data: QuestionRequest):

    answer = ask_claude(data.question)

    return {
        "question": data.question,
        "answer": answer
    }