# AskBuddy 🤖 — Conversational AI Assistant

AskBuddy is a Streamlit conversational AI application built with Python and LangChain. It supports two interchangeable LLM providers: Google Gemini and Groq.

> **Current milestone:** provider abstraction and conversation-history support. Document ingestion and retrieval-augmented generation (RAG) are planned next; this version is not yet a RAG application.

## Features

- Switch between Groq and Google Gemini from the sidebar.
- Keep provider-specific credentials outside source code.
- Use one provider-neutral LangChain message flow.
- Preserve conversation context across turns in the current Streamlit session.
- Configure model IDs through environment variables.
- Clear the current conversation.
- Unit tests for provider construction and chat-history conversion.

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

- Python 3.10+
- Streamlit
- LangChain
- langchain-groq
- langchain-google-genai
- python-dotenv
- pytest (development)

## Setup and run locally

Use Python 3.10 or newer. GitHub's `main` branch contains the merged application. Create a new virtual environment on each operating system; do not copy a virtual environment between machines.

### Fedora Linux

1. Install the basic tools if they are not already installed:

   ```bash
   sudo dnf install git python3 python3-pip
   ```

2. Clone the repository. A fresh clone checks out the default `main` branch automatically:

   ```bash
   cd ~/Desktop
   git clone https://github.com/Prashant24-e/GenAi_ChatBot.git
   cd GenAi_ChatBot
   ```

   If you already have a clone, update it instead:

   ```bash
   git switch main
   git pull origin main
   ```

3. Create and activate a fresh virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Run the activation command again whenever you open a new terminal for this project.

4. Install the application dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Create your local environment file:

   ```bash
   cp .env.example .env
   nano .env
   ```

   Add your own provider API keys and model IDs. Example:

   ```env
   GOOGLE_API_KEY=your_google_api_key
   GROQ_API_KEY=your_groq_api_key
   GEMINI_MODEL=gemini-3.5-flash-lite
   GROQ_MODEL=openai/gpt-oss-120b
   ```

   Replace the example values with real keys. Save in Nano with **Ctrl+O**, press **Enter**, then exit with **Ctrl+X**. You need a key only for a provider you intend to use; having both lets you test both options.

6. Start AskBuddy:

   ```bash
   streamlit run app.py
   ```

   Streamlit prints a local URL (usually `http://localhost:8501`). Open it in your browser.

7. Verify both providers:
   - Select **Groq** and send a test prompt.
   - Select **Gemini** and send a test prompt.
   - Ask a follow-up question to verify conversation context is passed.
   - Use **Clear conversation** to verify the session can be reset.

8. To stop the server, press **Ctrl+C** in the terminal. To leave the virtual environment, run `deactivate`.

### Windows PowerShell

Create a separate virtual environment on Windows:

```powershell
git clone https://github.com/Prashant24-e/GenAi_ChatBot.git
cd GenAi_ChatBot
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
streamlit run app.py
```

If PowerShell blocks activation, use an approved shell or follow the Python documentation for your machine's execution policy.

## Run tests

Install development dependencies and run the unit tests:

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the tests on Python 3.10, 3.11, and 3.12 for pushes to the main/feature branches and pull requests targeting main. Tests mock provider clients and credentials; they do not make live API calls.

## API keys and secret safety

- Keep real credentials in your local `.env` file.
- The `.gitignore` excludes `.env`, `.venv/`, and `.streamlit/secrets.toml`.
- Commit `.env.example` only; it must contain placeholders, never real credentials.
- Never paste API keys into source files, README content, screenshots, chat messages, or Git commits.
- If a key is accidentally committed or exposed, revoke/rotate it with the provider immediately.

## Model configuration

Default model IDs in `.env.example`:

- Gemini: `gemini-3.5-flash-lite`
- Groq: `openai/gpt-oss-120b`

Override them with `GEMINI_MODEL` and `GROQ_MODEL`. Model availability and provider naming can change; check the provider's current model catalogue if a model-not-found or access error occurs.

## Streamlit Community Cloud

Set the app's **Main file path** to `app.py`, then add the required keys in **App settings → Secrets**:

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
- **Port 8501 is already in use:** stop the other Streamlit process or use `streamlit run app.py --server.port 8502`.

## Current limitations and next milestones

- No document upload or ingestion pipeline yet.
- No embeddings, vector store, BM25, or retrieval yet.
- No source citations or RAG evaluation yet.
- Conversation history is session-scoped and is not persisted to a database.
- Dependencies currently use compatible version ranges rather than a generated lock file; a fully pinned lock should be produced after validating the chosen environment.

Planned next: document ingestion, chunking, vector retrieval, hybrid search, reranking, grounded answers with source citations, abstention checks, and a repeatable evaluation dataset.

## Author

Prashant Chauhan — https://github.com/Prashant24-e
