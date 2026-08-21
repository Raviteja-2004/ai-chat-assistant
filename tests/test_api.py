from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@patch("app.api.routes.get_chat_service")
def test_chat_valid_message(mock_get_service):
    mock_service = MagicMock()
    mock_service.send_message.return_value = ("Hi! How can I help?", "conv-123")
    mock_get_service.return_value = mock_service

    response = client.post("/chat", json={"message": "Hello"})
    assert response.status_code == 200
    body = response.json()
    assert body["response"] == "Hi! How can I help?"
    assert body["conversation_id"] == "conv-123"


def test_chat_empty_message():
    response = client.post("/chat", json={"message": ""})
    assert response.status_code == 400


def test_chat_missing_field():
    response = client.post("/chat", json={})
    assert response.status_code == 422


@patch("app.api.routes.get_chat_service")
def test_chat_service_failure(mock_get_service):
    from app.services.llm_service import LLMServiceError

    mock_service = MagicMock()
    mock_service.send_message.side_effect = LLMServiceError("The AI service returned an error.")
    mock_get_service.return_value = mock_service

    response = client.post("/chat", json={"message": "Hello"})
    assert response.status_code == 502
