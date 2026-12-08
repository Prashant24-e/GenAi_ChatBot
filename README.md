# AskBuddy 🤖 — Conversational AI Assistant

AskBuddy is a Streamlit conversational AI application built with Python and LangChain. It supports two interchangeable LLM providers: Google Gemini and Groq.

> Current milestone: provider abstraction and conversation-history support. Document ingestion and retrieval-augmented generation (RAG) are planned next; this version should not yet be described as a RAG application.

## Features

- Switch between Groq and Google Gemini from the sidebar.
- Keep provider-specific credentials outside source code.
- Use one provider-neutral LangChain message flow.
- Preserve conversation context across turns in the current Streamlit session.
- Configure model IDs through environment variables.
- Clear the current conversation.

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit chat UI]
    UI --> S[Provider selector]
    S --> F[LLM provider factory]
    F --> G[Groq ChatGroq]
    F --> M[Gemini ChatGoogleGenerativeAI]
    G --> R[Assistant response]
    M --> R
    R --> UI
    UI <--> H[Session conversation history]
```

## Tech stack

- Python
- Streamlit
- LangChain
- langchain-groq
- langchain-google-genai
- python-dotenv

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Prashant24-e/GenAi_ChatBot.git
   cd GenAi_ChatBot
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and add the key(s) for the provider(s) you want to use:

   ```env
   GOOGLE_API_KEY=...
   GROQ_API_KEY=...
   ```

   You only need the key for the provider you select. Never commit `.env` or Streamlit secrets.

5. Start the application:

   ```bash
   streamlit run 1_qna_bot.py
   ```

## Model configuration

Defaults:

- Gemini: `gemini-3.5-flash-lite`
- Groq: `openai/gpt-oss-120b`

Override them with `GEMINI_MODEL` and `GROQ_MODEL`. Provider model availability can change; check the provider's current model catalogue before deployment.

## Streamlit Community Cloud

Add the required keys in **App settings → Secrets**:

```toml
GOOGLE_API_KEY = "your-google-api-key"
GROQ_API_KEY = "your-groq-api-key"
```

The application reads Streamlit Secrets first and falls back to local environment variables.

## Current limitations and next milestones

- No document upload or ingestion pipeline yet.
- No embeddings, vector store, BM25, or retrieval yet.
- No source citations or RAG evaluation yet.
- Conversation history is session-scoped and is not persisted to a database.
- No automated test suite yet.

Planned next: document ingestion, chunking, vector retrieval, hybrid search, reranking, grounded answers with source citations, abstention checks, and a repeatable evaluation dataset.

## Author

Prashant Chauhan — https://github.com/Prashant24-e
