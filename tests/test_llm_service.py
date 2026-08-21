from unittest.mock import MagicMock, patch

import anthropic
import pytest

from app.services.llm_service import LLMService, LLMServiceError


def make_text_response(text: str):
    block = MagicMock()
    block.type = "text"
    block.text = text
    response = MagicMock()
    response.content = [block]
    return response


@patch("app.services.llm_service.settings")
@patch("app.services.llm_service.anthropic.Anthropic")
def test_get_response_success(mock_anthropic_cls, mock_settings):
    mock_settings.anthropic_api_key = "fake-key"
    mock_settings.llm_model = "claude-sonnet-5"
    mock_settings.llm_max_tokens = 1024

    mock_client = MagicMock()
    mock_client.messages.create.return_value = make_text_response("Hello there!")
    mock_anthropic_cls.return_value = mock_client

    service = LLMService()
    result = service.get_response([{"role": "user", "content": "Hi"}], "system prompt")

    assert result == "Hello there!"


@patch("app.services.llm_service.settings")
def test_missing_api_key_raises(mock_settings):
    mock_settings.anthropic_api_key = ""
    with pytest.raises(LLMServiceError):
        LLMService()


@patch("app.services.llm_service.settings")
@patch("app.services.llm_service.anthropic.Anthropic")
def test_authentication_error_is_wrapped(mock_anthropic_cls, mock_settings):
    mock_settings.anthropic_api_key = "fake-key"
    mock_settings.llm_model = "claude-sonnet-5"
    mock_settings.llm_max_tokens = 1024

    mock_client = MagicMock()
    mock_client.messages.create.side_effect = anthropic.AuthenticationError(
        message="bad key", response=MagicMock(), body=None
    )
    mock_anthropic_cls.return_value = mock_client

    service = LLMService()
    with pytest.raises(LLMServiceError):
        service.get_response([{"role": "user", "content": "Hi"}], "system prompt")


@patch("app.services.llm_service.settings")
@patch("app.services.llm_service.anthropic.Anthropic")
def test_malformed_response_raises(mock_anthropic_cls, mock_settings):
    mock_settings.anthropic_api_key = "fake-key"
    mock_settings.llm_model = "claude-sonnet-5"
    mock_settings.llm_max_tokens = 1024

    mock_client = MagicMock()
    bad_response = MagicMock()
    bad_response.content = None
    mock_client.messages.create.return_value = bad_response
    mock_anthropic_cls.return_value = mock_client

    service = LLMService()
    with pytest.raises(LLMServiceError):
        service.get_response([{"role": "user", "content": "Hi"}], "system prompt")
