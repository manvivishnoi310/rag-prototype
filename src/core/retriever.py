from .embeddings import EmbeddingStore
from src.utils.logging import log_info

class Retriever:
    def __init__(self, embedding_store: EmbeddingStore):
        self.embedding_store = embedding_store

    def retrieve(self, query: str):
        log_info(f"Retrieving documents for query: {query}")
        return self.embedding_store.query(query)
