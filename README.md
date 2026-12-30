# Zorvex AI Assistant

A local, RAG-powered AI assistant that answers employee questions using Zorvex Technologies' knowledge base. The assistant supports streamed responses, company-document search, weather and time tools, and resumable chat history.

## Features

- **Knowledge Base (RAG):** Searches company policies with cosine similarity over document embeddings.
- **Tool Calling:** Supports company knowledge search, weather lookup, and current-time requests.
- **Streaming Responses:** Displays assistant output as it is generated.
- **Persistent Conversations:** Automatically saves chat history and allows resumable sessions.
- **Chat Commands:** Start, list, and resume conversations from the terminal.
- **Local-first:** Uses Ollama-compatible OpenAI endpoints and a local Chroma-compatible vector store.

## Demo

### Terminal Assistant

![Terminal AI assistant demonstrating chat resume and knowledge-base responses](docs/screenshots/terminal-assistant.png)

## Project Structure

```text
.
├── simple_ai_assistance.py  # Interactive CLI assistant
├── memory.py                # Chat history save/load utilities
├── rag.py                   # Document loading, chunking, embeddings, and search
├── tools.py                 # Tool definitions and tool-call execution
├── chroma_simple.py         # Chroma database experimentation
├── utilities/
│   └── utilities.py         # Debug logging
├── Knowledge_Base/
│   ├── *.txt                # Company knowledge source documents
│   └── vector_store.json    # Generated document embeddings
└── chat_history/            # Automatically saved conversations
```

## How It Works

1. Text files in `Knowledge_Base/` are divided into paragraph chunks.
2. Each chunk is converted into an embedding through the configured embedding model.
3. Embeddings are stored in `Knowledge_Base/vector_store.json`.
4. A user query is embedded and compared with stored chunks using cosine similarity.
5. The most relevant passages are sent to the assistant as tool results.
6. The assistant generates a grounded response and appends source references.

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running locally
- An Ollama chat model
- An Ollama embedding model

## Installation

```bash
git clone https://github.com/Adarsh8434/AILearning.git
cd AILearning
python -m venv .venv
source .venv/bin/activate
pip install openai python-dotenv numpy requests
ollama pull qwen3:1.7b
ollama pull nomic-embed-text
```

On Windows PowerShell, activate the virtual environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Configuration

Create or update `.env` in the project root:

```dotenv
BASE_URL=http://localhost:11434/v1
API_KEY=DUMMY
MODEL=qwen3:1.7b
EMBED_MODEL=nomic-embed-text
DEBUG=TRUE

KB_FOLDER=Knowledge_Base
VECTOR_STORE_FILE=Knowledge_Base/vector_store.json
CHAT_FOLDER=chat_history
```

`API_KEY` can remain `DUMMY` because the local Ollama OpenAI-compatible endpoint does not require a real key.

## Run the Assistant

Start Ollama, then run:

```bash
python simple_ai_assistance.py
```

The first run generates embeddings for the knowledge-base documents and saves them to `Knowledge_Base/vector_store.json`.

## Chat Commands

| Command | Action |
|---|---|
| `/new` | Start a new chat |
| `/chats` | List saved chats |
| `/resume` | Resume a saved chat |
| `quit`, `exit`, or `bye` | Exit the assistant |

The assistant also asks whether to continue the most recently updated chat when the program starts.

## Knowledge Base

Place plain-text `.txt` documents inside `Knowledge_Base/`. The current examples cover:

- Hiring
- HR procedures
- Leave policy
- Medical policy
- Incident/RCA documentation
- Travel expenses
- Technical processes

For company-specific answers, the assistant is instructed to use retrieved knowledge-base passages and cite the source, for example:

```text
(leave_policy.txt #3)
```

## Available Tools

| Tool | Purpose |
|---|---|
| `search_knowledge_base` | Finds relevant passages in company documents |
| `get_city_weather` | Retrieves current weather from wttr.in |
| `generate_time` | Returns the current system date and time |

## Development Notes

- The vector store is reused after it is created. Delete `Knowledge_Base/vector_store.json` to rebuild embeddings.
- Set `DEBUG=FALSE` to reduce command-line logging.
- Chat sessions are stored as JSON in `chat_history/`.
- To use a different Ollama model, update `MODEL` and `EMBED_MODEL` in `.env`.

## License

Add a license for the project before publishing it publicly.
