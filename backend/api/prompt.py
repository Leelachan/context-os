from fastapi import APIRouter

from schemas.prompt import PromptRequest
from database.session_repository import get_all_sessions
from services.analytics_service import generate_analytics

router = APIRouter()


@router.post("/")
def process_prompt(request: PromptRequest):
    return {
        "received_text": request.text,
        "message": "Prompt received successfully!"
    }


@router.get("/sessions")
def get_sessions():
    return get_all_sessions()


@router.get("/analytics")
def get_analytics():
    sessions = get_all_sessions()
    return generate_analytics(sessions)