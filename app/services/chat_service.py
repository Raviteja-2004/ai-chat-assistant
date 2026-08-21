"""Owns conversation history and orchestrates prompt + LLM calls."""

import uuid

from app.config import settings
from app.services.llm_service import LLMService
from app.utils.prompts import build_system_prompt


class ChatService:
    def __init__(self, llm_service: LLMService):
        self._llm = llm_service
        self._system_prompt = build_system_prompt()
        # conversation_id -> list of {"role": "user"|"assistant", "content": str}
        self._conversations: dict[str, list[dict]] = {}

    def start_conversation(self) -> str:
        conversation_id = str(uuid.uuid4())
        self._conversations[conversation_id] = []
        return conversation_id

    def send_message(self, message: str, conversation_id: str | None = None) -> tuple[str, str]:
        """
        Adds the user's message to history, calls the LLM with full context,
        stores the reply, and returns (reply_text, conversation_id).
        """
        if conversation_id is None or conversation_id not in self._conversations:
            conversation_id = self.start_conversation()

        history = self._conversations[conversation_id]
        history.append({"role": "user", "content": message})
        history = history[-settings.max_history_messages:]

        reply = self._llm.get_response(history, self._system_prompt)

        self._conversations[conversation_id].append({"role": "assistant", "content": reply})
        return reply, conversation_id

    def get_history(self, conversation_id: str) -> list[dict]:
        return self._conversations.get(conversation_id, [])
