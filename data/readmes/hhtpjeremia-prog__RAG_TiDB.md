# RAG_TiDB

A question-answering chatbot built with Retrieval-Augmented Generation (RAG) using `BAAI/bge-m3` embeddings, TiDB Cloud vector search, and Ollama.

## Pipeline Overview

1. **Knowledge Ingestion (`notebooks/notebook.ipynb`)**: Reads question-and-answer records from `refdata/data-knowledge.csv`, encodes each entry into a vector with `BAAI/bge-m3`, and inserts the text and embedding into the TiDB `documents` table.
2. **Vector Retrieval (`src/chatbot.py`)**: Encodes the user query with `BAAI/bge-m3` and queries TiDB using `vec_cosine_distance(embedding, ...)` to fetch the top-k closest documents (`k_top = 5` by default).
3. **Response Generation (`src/chatbot.py`)**: Combines the retrieved text snippets into a prompt and sends it to a local or remote Ollama server (default model: `qwen3.5:2b`).

## Folder Structure

```text
RAG_TiDB/
├── .env.example
├── .editorconfig
├── .gitattributes
├── .gitignore
├── pyproject.toml
├── README.md
├── notebooks/
│   ├── chatbot.ipynb
│   └── notebook.ipynb
├── refdata/
│   ├── data-knowledge.csv
│   └── isrgrootx1.pem
├── requirements/
│   └── requirements.txt
├── src/
│   ├── __init__.py
│   └── chatbot.py
└── test/
    └── conftest.py
```

## Security Notice

All database credentials, hosts, and service endpoints are loaded from environment variables at runtime. Never commit `.env` files, API keys, or private credentials to version control. The `refdata/isrgrootx1.pem` file is the public ISRG Root X1 CA certificate used to verify TLS connections to TiDB Cloud.

## Setup

1. Create and activate a Python virtual environment:

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements/requirements.txt
   ```

3. Create your `.env` file from the template and fill in your own TiDB Cloud and Ollama values:

   ```bash
   copy .env.example .env
   ```

   Required environment variables:
   - `TIDB_HOST`: TiDB Cloud host address
   - `TIDB_USER`: TiDB Cloud database username
   - `TIDB_PASSWORD`: TiDB Cloud database password
   - `TIDB_DATABASE`: Target database name

   Optional environment variables (with defaults):
   - `TIDB_PORT`: Default `4000`
   - `TIDB_SSL_CA`: Default `refdata/isrgrootx1.pem`
   - `OLLAMA_HOST`: Default `http://localhost:11434`

4. Run the CLI chatbot from the repository root:

   ```bash
   python src/chatbot.py
   ```
