"""HTTP endpoints: /health and /chat."""

import logging

from fastapi import APIRouter, HTTPException

from app.config import settings
from app.models.schemas import ChatRequest, ChatResponse, HealthResponse
from app.services.chat_service import ChatService
from app.services.llm_service import LLMService, LLMServiceError
from app.utils.helpers import is_blank

logger = logging.getLogger(__name__)

router = APIRouter()

# Built once and reused across requests so conversation history persists
# in memory for the life of the server process.
_llm_service: LLMService | None = None
_chat_service: ChatService | None = None


def get_chat_service() -> ChatService:
    global _llm_service, _chat_service
    if _chat_service is None:
        _llm_service = LLMService()
        _chat_service = ChatService(_llm_service)
    return _chat_service


@router.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="ok")


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if is_blank(request.message):
        raise HTTPException(status_code=400, detail="Message cannot be empty.")

    if len(request.message) > settings.max_message_length:
        raise HTTPException(
            status_code=400,
            detail=f"Message is too long (max {settings.max_message_length} characters).",
        )

    try:
        service = get_chat_service()
    except LLMServiceError as exc:
        logger.error("Failed to initialize chat service: %s", exc)
        raise HTTPException(status_code=500, detail="AI service is not configured correctly.")

    try:
        reply, conversation_id = service.send_message(
            request.message, request.conversation_id
        )
    except LLMServiceError as exc:
        logger.error("LLM call failed: %s", exc)
        raise HTTPException(status_code=502, detail=str(exc))

    return ChatResponse(response=reply, conversation_id=conversation_id)
