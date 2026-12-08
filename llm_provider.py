import os

import streamlit as st
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI


def get_secret(name: str) -> str | None:
    """Read a secret from Streamlit Cloud or the local environment."""
    try:
        value = st.secrets.get(name)
        if value:
            return str(value)
    except Exception:
        # Streamlit secrets may be unavailable during local development.
        pass

    return os.getenv(name)


def build_llm(provider: str):
    """Build the selected chat model behind a provider-neutral interface."""
    if provider == "Groq":
        api_key = get_secret("GROQ_API_KEY")
        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Add it to .env or Streamlit Secrets."
            )

        model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        return ChatGroq(
            model=model_name,
            api_key=api_key,
            temperature=0.2,
        )

    if provider == "Gemini":
        api_key = get_secret("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY is missing. Add it to .env or Streamlit Secrets."
            )

        model_name = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
        return ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=api_key,
            temperature=0.2,
        )

    raise ValueError(f"Unsupported LLM provider: {provider}")
