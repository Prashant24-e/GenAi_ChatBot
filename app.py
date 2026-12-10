from dotenv import load_dotenv
import streamlit as st

from chat_utils import stream_response, to_langchain_messages
from llm_provider import build_llm

load_dotenv()

st.set_page_config(page_title="AskBuddy", page_icon="🤖")
st.title("AskBuddy 🤖")
st.caption("A conversational AI assistant with selectable LLM providers.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Settings")
    provider = st.selectbox("LLM provider", options=["Groq", "Gemini"], index=0)
    st.caption(
        "Groq and Gemini use separate API keys. "
        "Changing providers does not delete this chat."
    )
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

query = st.chat_input("Ask AskBuddy anything...")

if query:
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):
        try:
            llm = build_llm(provider)

            messages = to_langchain_messages(
                st.session_state.messages
            )

            answer = st.write_stream(
                stream_response(llm, messages)
            )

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
