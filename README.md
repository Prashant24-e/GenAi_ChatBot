# AskBuddy 🤖 — Conversational AI Assistant

AskBuddy is a Streamlit conversational AI application built with Python and LangChain. It supports two interchangeable LLM providers: Google Gemini and Groq.

> **Current milestone:** provider abstraction and conversation-history support. Document ingestion and retrieval-augmented generation (RAG) are planned next; this version should not yet be described as a RAG application.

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

## Setup and run locally

These instructions are written so the project can be set up again on a fresh machine. GitHub is the source of truth for the code; create a new virtual environment on each operating system rather than copying one from another machine.

### Fedora Linux (tested development environment)

1. Install the basic tools if they are not already installed:

   ```bash
   sudo dnf install git python3 python3-pip
   ```

2. Clone the repository and enter its directory:

   ```bash
   cd ~/Desktop
   git clone https://github.com/Prashant24-e/GenAi_ChatBot.git
   cd GenAi_ChatBot
   ```

3. Check out the feature branch containing the dual-provider implementation:

   ```bash
   git fetch origin
   git checkout feat/dual-llm-provider
   git pull origin feat/dual-llm-provider
   ```

   If the branch has already been checked out and is current, you do not need to repeat this step every time.

4. Create a fresh Python virtual environment and activate it:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Your terminal prompt should now show `.venv`. Run the activation command again whenever you open a new terminal for this project.

5. Upgrade pip and install the project dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Create your local environment file:

   ```bash
   cp .env.example .env
   nano .env
   ```

   Add your own provider API keys and model IDs. For example:

   ```env
   GOOGLE_API_KEY=your_google_api_key
   GROQ_API_KEY=your_groq_api_key
   GEMINI_MODEL=gemini-3.5-flash-lite
   GROQ_MODEL=openai/gpt-oss-120b
   ```

   Replace the example values with your real keys. Save in Nano with **Ctrl+O**, press **Enter**, then exit with **Ctrl+X**. You need a key only for a provider you intend to use; having both lets you test both options.

7. Start AskBuddy:

   ```bash
   streamlit run 1_qna_bot.py
   ```

   Streamlit normally prints a local URL in the terminal (usually `http://localhost:8501`). Open that URL in your browser.

8. Verify both providers:
   - Select **Groq** in the sidebar and send a test prompt.
   - Select **Gemini** and send a test prompt.
   - Ask a follow-up question to verify conversation context is passed.
   - Use the clear-chat control to verify the session can be reset.

9. When finished, stop the running Streamlit server with **Ctrl+C** in the terminal. To leave the virtual environment, run:

   ```bash
   deactivate
   ```

### Windows PowerShell

The Python virtual environment is operating-system-specific. On Windows, create a separate one:

```powershell
git clone https://github.com/Prashant24-e/GenAi_ChatBot.git
cd GenAi_ChatBot
git checkout feat/dual-llm-provider
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
streamlit run 1_qna_bot.py
```

If PowerShell blocks virtual-environment activation, use the Python environment activation guidance for your Windows policy or run the project from a permitted shell such as Command Prompt.

## API keys and secret safety

- Keep real credentials in your local `.env` file.
- The `.gitignore` excludes `.env`, `.venv/`, and `.streamlit/secrets.toml`.
- Commit `.env.example` only; it must contain placeholders, never real credentials.
- Never paste API keys into source files, README content, screenshots, chat messages, or Git commits.
- If a key is accidentally committed or exposed, revoke/rotate it with the provider immediately.

## Model configuration

Default model IDs in the example configuration:

- Gemini: `gemini-3.5-flash-lite`
- Groq: `openai/gpt-oss-120b`

Override them with `GEMINI_MODEL` and `GROQ_MODEL`. Model availability and provider naming can change, so check the provider's current model catalogue if a model-not-found or access error occurs.

## Streamlit Community Cloud

Add the required keys in **App settings → Secrets**:

```toml
GOOGLE_API_KEY = "your-google-api-key"
GROQ_API_KEY = "your-groq-api-key"
```

The application reads Streamlit Secrets first and falls back to local environment variables.

## Troubleshooting

- **`python: command not found`:** on Fedora, use `python3` to create the environment, then use `python` after activating it.
- **`No module named ...`:** activate `.venv` and run `pip install -r requirements.txt` again.
- **The `streamlit` command is not found:** check that `.venv` is active, then reinstall requirements.
- **API key missing/invalid:** check spelling in `.env`, ensure there are no extra quotes or spaces around the assignment, and confirm the key is active for that provider.
- **Model not found or access denied:** verify the model ID and account access with the provider; update the matching model variable in `.env`.
- **Port 8501 is already in use:** stop the other Streamlit process or start with `streamlit run 1_qna_bot.py --server.port 8502`.

## Current limitations and next milestones

- No document upload or ingestion pipeline yet.
- No embeddings, vector store, BM25, or retrieval yet.
- No source citations or RAG evaluation yet.
- Conversation history is session-scoped and is not persisted to a database.
- No automated test suite yet.

Planned next: document ingestion, chunking, vector retrieval, hybrid search, reranking, grounded answers with source citations, abstention checks, and a repeatable evaluation dataset.

## Author

Prashant Chauhan — https://github.com/Prashant24-e
