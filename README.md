# RAG_using_langchain


A Streamlit retrieval-augmented generation (RAG) application that answers questions using documents stored in a local Chroma vector database. Answers are generated with Groq and the retrieved document text is shown as evidence in the sidebar.

## Features

- Chat-style Streamlit interface
- PDF and text document retrieval
- Local Chroma vector database
- Adjustable number of retrieved documents
- Source name, page number, and text excerpt display
- Answers generated only from retrieved context

## Project Structure

```text
rag_from_scratch/
|-- src/
|   |-- main.py                 # Streamlit application
|   |-- config/settings.py      # Environment configuration
|   |-- ingestion/              # Document loading and RAG pipeline
|   |-- models/                 # Groq LLM and embedding model
|   |-- prompt/                 # RAG prompt
|   |-- vector_database/        # Chroma database and retriever
|   |-- data/unchunked/         # Source PDF, TXT, and Markdown files
|   `-- database/               # Local persisted Chroma database
|-- pyproject.toml
|-- uv.lock
`-- .env
```

## Requirements

- Windows, macOS, or Linux
- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) package manager
- A Groq API key
- Internet access for downloading model dependencies on the first run

## Setup

From the project root:

```powershell
uv sync
```

Create or update `.env` in the project root. Use the variable names below exactly as written:

```dotenv
EMBEDDING_MODEL=Qwen/Qwen3-Embedding-0.6B
GROK_API=your_groq_api_key
BASE_URL=https://api.groq.com
MODEL_NAME=llama-3.3-70b-versatile
VECTOR_DB_NAME=rag_collection
CHUNK_SIZE=1000
OVERLAP_SIZE=200
TOP_K=5
```

`GROK_API` is the Groq API key variable name used by the current configuration.

The project already includes an example source PDF and a persisted Chroma database. To use additional documents, place PDF, TXT, or Markdown files in:

```text
src/data/unchunked/
```

## Run the App

Start Streamlit with `uv`:

```powershell
uv run streamlit run src/main.py
```

Or activate the virtual environment and run it directly:

```powershell
.venv\Scripts\Activate.ps1
streamlit run src/main.py
```

Streamlit normally opens the app at:

```text
http://localhost:8501
```

## Using the App

1. Open the application in your browser.
2. Use the **Select a value for the number of documents to retrieve** slider to choose how many documents to include.
3. Enter a question in the chat input.
4. Review the answer and use the **Evidence** sidebar to inspect source names, pages, locations, and excerpts.

The default source data is in [src/data/unchunked/](/src/data/unchunked/), and the local vector database is in [src/database/](/src/database/).
