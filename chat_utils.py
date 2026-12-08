from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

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
                    parts.append(str(text))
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
