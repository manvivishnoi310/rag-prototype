from pinecone import Pinecone, ServerlessSpec
from src.config.settings import settings
from sentence_transformers import SentenceTransformer

class PineconeEmbeddingStore:
    def __init__(self, model_name):
        self.model_name = model_name
        self.embedder = SentenceTransformer(model_name)

        self.pinecone = Pinecone(api_key=settings.PINECONE_API_KEY)

        if settings.PINECONE_INDEX not in self.pinecone.list_indexes().names():
            self.pinecone.create_index(
                name=settings.PINECONE_INDEX,
                dimension=384,
                metric='cosine',
                spec=ServerlessSpec(
                    cloud='aws',
                    region=settings.PINECONE_ENV
                )
            )

        self.index = self.pinecone.Index(settings.PINECONE_INDEX)

    def build_index(self, chunks):
        vectors = []
        for i, (doc_id, chunk) in enumerate(chunks):  # ✅ expects (doc_id, chunk)
            embedding = self.embedder.encode(chunk)
            vectors.append({
                "id": f"{doc_id}_{i}",
                "values": embedding.tolist(),
                "metadata": {"doc_id": doc_id, "text": chunk}
            })
        self.index.upsert(vectors)


    def query(self, query_text, top_k=5):
        query_embedding = self.embedder.encode(query_text).tolist()
        result = self.index.query(
            vector=query_embedding,
            top_k=top_k,
            include_metadata=True
        )
        return result.get('matches', [])
