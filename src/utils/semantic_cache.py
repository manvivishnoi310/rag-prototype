import numpy as np
from sentence_transformers import SentenceTransformer

class SemanticCache:
    def __init__(self, model_name="all-MiniLM-L6-v2", threshold=0.9):
        self.model = SentenceTransformer(model_name)
        self.cache = []  # list of tuples: (query_text, embedding, answer)
        self.threshold = threshold

    def get(self, query: str):
        query_vec = self.model.encode([query])[0]
        for cached_query, cached_vec, cached_answer in self.cache:
            similarity = self._cosine_similarity(query_vec, cached_vec)
            if similarity >= self.threshold:
                return cached_answer
        return None

    def add(self, query: str, answer: str):
        vec = self.model.encode([query])[0]
        self.cache.append((query, vec, answer))

    def _cosine_similarity(self, vec1, vec2):
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))
