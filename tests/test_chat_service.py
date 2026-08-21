from unittest.mock import MagicMock

from app.services.chat_service import ChatService


def make_chat_service(reply_text="mocked reply"):
    mock_llm = MagicMock()
    mock_llm.get_response.return_value = reply_text
    return ChatService(mock_llm), mock_llm


def test_new_conversation_gets_id():
    service, _ = make_chat_service()
    reply, conversation_id = service.send_message("Hello")
    assert reply == "mocked reply"
    assert conversation_id is not None


def test_history_persists_across_messages():
    service, mock_llm = make_chat_service()
    _, conversation_id = service.send_message("My name is Ugesh")
    service.send_message("What is my name?", conversation_id)

    history = service.get_history(conversation_id)
    contents = [m["content"] for m in history]
    assert "My name is Ugesh" in contents
    assert "What is my name?" in contents


def test_multiple_messages_call_llm_each_time():
    service, mock_llm = make_chat_service()
    _, cid = service.send_message("first")
    service.send_message("second", cid)
    assert mock_llm.get_response.call_count == 2
