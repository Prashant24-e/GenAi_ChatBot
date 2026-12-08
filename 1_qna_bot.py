from dotenv import load_dotenv
import streamlit as st

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from llm_provider import build_llm

load_dotenv()

st.set_page_config(page_title="AskBuddy", page_icon="🤖")
st.title("AskBuddy 🤖")
st.caption("A conversational AI assistant with selectable LLM providers.")

SYSTEM_PROMPT = (
    "You are AskBuddy, a helpful and honest AI assistant. "
    "Answer clearly. If you are unsure, say so rather than inventing facts."
)


def extract_text(content):
    """Convert LangChain message content into displayable text."""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for part in content:
            if isinstance(part, dict):
                text = part.get("text")
                if text:
                    parts.append(text)
            else:
                parts.append(str(part))
        return "\n".join(parts)

    return str(content)


def to_langchain_messages(history):
    """Convert Streamlit's stored conversation into LangChain messages."""
    messages = [SystemMessage(content=SYSTEM_PROMPT)]

    for item in history:
        if item["role"] == "user":
            messages.append(HumanMessage(content=item["content"]))
        elif item["role"] == "assistant":
            messages.append(AIMessage(content=item["content"]))

    return messages


if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Settings")
    provider = st.selectbox(
        "LLM provider",
        options=["Groq", "Gemini"],
        index=0,
    )
    st.caption(
        "Groq and Gemini use separate API keys. "
        "Changing providers does not delete this chat."
    )

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Render the existing conversation.
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

query = st.chat_input("Ask AskBuddy anything...")

if query:
    st.session_state.messages.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        try:
            llm = build_llm(provider)
            response = llm.invoke(
                to_langchain_messages(st.session_state.messages)
            )
            answer = extract_text(response.content)
            st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except ValueError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.error(
                f"{provider} request failed. Check the API key, model name, "
                "provider availability, and network connection."
            )
            st.caption(f"Technical details: {type(exc).__name__}: {exc}")
