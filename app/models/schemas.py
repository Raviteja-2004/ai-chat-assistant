"""Request/response shapes for the API, used for validation."""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="The user's message")
    conversation_id: str | None = Field(
        default=None,
        description="Existing conversation to continue. Omit to start a new one.",
    )


class ChatResponse(BaseModel):
    response: str
    conversation_id: str


class HealthResponse(BaseModel):
    status: str


class ErrorResponse(BaseModel):
    error: str
