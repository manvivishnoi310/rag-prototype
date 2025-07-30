# Mini RAG Prototype

This is a mini Retrieval-Augmented Generation (RAG) system built using LangChain, FAISS, and OpenAI.

## Features

- Loads and chunks .txt/.pdf/.md documents
- Generates embeddings using OpenAI
- Stores vectors in FAISS
- Answers user questions using retrieved content

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_key_here
python run_demo.py
