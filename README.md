# Mini RAG Prototype

This project implements a minimal Retrieval-Augmented Generation (RAG) system. It loads local documents, splits them into chunks, stores them as vector embeddings using SentenceTransformers + FAISS, and uses Gemini or OpenAI to generate answers to user queries based on the retrieved content.

---

## Features

- Loads and processes `.txt`, `.md`, and `.pdf` files
- Splits large documents into manageable text chunks
- Embeds chunks using `sentence-transformers`
- Stores and searches vectors with FAISS
- Uses Google Gemini (or OpenAI) to generate answers
- Exposes a simple FastAPI `/query` endpoint

---

## Requirements

- Python 3.10+
- pip
- Google Gemini API key (or OpenAI API key)
- git (optional, if cloning)

---

## Setup Instructions


python3 -m venv .venv
source .venv/bin/activate


pip install --upgrade pip
pip install -r requirements.txt


To start the FastAPI server:

uvicorn src.api.server:app --reload

Test with curl

curl -X POST http://127.0.0.1:8000/query \
  -H "Content-Type: application/json" \
  -d '{"query": "who is Father Of Nation?"}'