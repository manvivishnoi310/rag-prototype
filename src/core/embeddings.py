from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

class EmbeddingStore:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.text_chunks = []

    def build_index(self, texts):
        texts = [t.strip() for t in texts if t.strip()]  # Remove blank chunks
        if not texts:
            raise ValueError("No valid text chunks to embed.")

        vectors = self.model.encode(texts, show_progress_bar=True)

        if len(vectors) == 0:
            raise ValueError("Embedding model returned 0 vectors. Check input text.")

        self.index = faiss.IndexFlatL2(vectors.shape[1])
        self.index.add(np.array(vectors))
        self.text_chunks = texts

    def query(self, query, k=5):
        query_vec = self.model.encode([query])
        D, I = self.index.search(query_vec, k)
        return [self.text_chunks[i] for i in I[0]]
