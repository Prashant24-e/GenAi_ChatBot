import pytest

import llm_provider


def test_build_groq_uses_groq_key_and_configured_model(monkeypatch):
    monkeypatch.setattr(llm_provider, "get_secret", lambda name: "groq-test-key")
    monkeypatch.setenv("GROQ_MODEL", "test-groq-model")
    captured = {}

    def fake_chat_groq(**kwargs):
        captured.update(kwargs)
        return "groq-client"

    monkeypatch.setattr(llm_provider, "ChatGroq", fake_chat_groq)
    result = llm_provider.build_llm("Groq")

    assert result == "groq-client"
    assert captured["api_key"] == "groq-test-key"
    assert captured["model"] == "test-groq-model"
    assert captured["temperature"] == 0.2


def test_build_gemini_uses_google_key_and_configured_model(monkeypatch):
    monkeypatch.setattr(llm_provider, "get_secret", lambda name: "google-test-key")
    monkeypatch.setenv("GEMINI_MODEL", "test-gemini-model")
    captured = {}

    def fake_chat_gemini(**kwargs):
        captured.update(kwargs)
        return "gemini-client"

    monkeypatch.setattr(
        llm_provider, "ChatGoogleGenerativeAI", fake_chat_gemini
    )
    result = llm_provider.build_llm("Gemini")

    assert result == "gemini-client"
    assert captured["google_api_key"] == "google-test-key"
    assert captured["model"] == "test-gemini-model"
    assert captured["temperature"] == 0.2


@pytest.mark.parametrize(
    ("provider", "expected_key"),
    [("Groq", "GROQ_API_KEY"), ("Gemini", "GOOGLE_API_KEY")],
)
def test_missing_provider_key_raises_clear_error(monkeypatch, provider, expected_key):
    monkeypatch.setattr(llm_provider, "get_secret", lambda name: None)

    with pytest.raises(ValueError, match=expected_key):
        llm_provider.build_llm(provider)


def test_unknown_provider_is_rejected():
    with pytest.raises(ValueError, match="Unsupported LLM provider"):
        llm_provider.build_llm("Unknown")
