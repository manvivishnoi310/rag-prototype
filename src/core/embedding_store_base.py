from abc import ABC, abstractmethod

class EmbeddingStoreBase(ABC):
    @abstractmethod
    def build_index(self, texts): pass

    @abstractmethod
    def query(self, query: str, k: int = 5): pass
