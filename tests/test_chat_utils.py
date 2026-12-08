from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from chat_utils import SYSTEM_PROMPT, extract_text, to_langchain_messages


def test_extract_text_returns_string_unchanged():
    assert extract_text("hello") == "hello"


def test_extract_text_joins_text_blocks():
    assert extract_text([{"text": "hello"}, {"text": "world"}]) == "hello\nworld"


def test_extract_text_handles_non_text_content():
    assert extract_text([{"type": "image"}, "fallback"]) == "{'type': 'image'}\nfallback"


def test_history_conversion_preserves_roles_and_order():
    messages = to_langchain_messages([
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello"},
        {"role": "user", "content": "How are you?"},
    ])

    assert isinstance(messages[0], SystemMessage)
    assert messages[0].content == SYSTEM_PROMPT
    assert isinstance(messages[1], HumanMessage)
    assert isinstance(messages[2], AIMessage)
    assert isinstance(messages[3], HumanMessage)
    assert [message.content for message in messages[1:]] == [
        "Hi", "Hello", "How are you?"
    ]
