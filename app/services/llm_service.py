"""Talks to the Anthropic Claude API and returns plain text responses."""

import logging

import anthropic

from app.config import settings

logger = logging.getLogger(__name__)


class LLMServiceError(Exception):
    """Raised when the LLM call fails for any reason."""


class LLMService:
    def __init__(self):
        if not settings.anthropic_api_key:
            raise LLMServiceError(
                "ANTHROPIC_API_KEY is not set. Add it to your .env file."
            )
        self._client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
        self._model = settings.llm_model
        self._max_tokens = settings.llm_max_tokens

    def get_response(self, messages: list[dict], system_prompt: str) -> str:
        """
        Sends a list of {"role": ..., "content": ...} messages plus a system
        prompt to Claude and returns the assistant's reply as plain text.
        """
        try:
            response = self._client.messages.create(
                model=self._model,
                max_tokens=self._max_tokens,
                system=system_prompt,
                messages=messages,
            )
        except anthropic.AuthenticationError as exc:
            logger.error("LLM authentication failed")
            raise LLMServiceError("Invalid or missing API key.") from exc
        except anthropic.RateLimitError as exc:
            logger.error("LLM rate limit hit")
            raise LLMServiceError("Rate limit exceeded. Try again shortly.") from exc
        except anthropic.APITimeoutError as exc:
            logger.error("LLM request timed out")
            raise LLMServiceError("The request to the AI service timed out.") from exc
        except anthropic.APIConnectionError as exc:
            logger.error("LLM network/connection error")
            raise LLMServiceError("Could not reach the AI service.") from exc
        except anthropic.APIStatusError as exc:
            logger.error("LLM API returned an error status: %s", exc.status_code)
            raise LLMServiceError("The AI service returned an error.") from exc

        return self._extract_text(response)

    @staticmethod
    def _extract_text(response) -> str:
        """Pulls the text out of the API response, defensively."""
        try:
            blocks = [block.text for block in response.content if block.type == "text"]
        except (AttributeError, TypeError) as exc:
            raise LLMServiceError("Unexpected response format from the AI service.") from exc

        text = "".join(blocks).strip()
        if not text:
            raise LLMServiceError("The AI service returned an empty response.")
        return text
