from src.utils.document_loader import load_documents
from src.utils.chunking import chunk_text
from src.core.retriever import Retriever
from src.core.agent import RAGAgent
from src.config.settings import settings
from src.core.pinecone_store import PineconeEmbeddingStore as EmbeddingStore

def init_rag_system():
    docs = load_documents(settings.CORPUS_PATH)  # returns (filename, full_text)

    all_chunks = []
    for filename, content in docs:
        chunks = chunk_text([(filename, content)], settings.CHUNK_SIZE, settings.OVERLAP)
        all_chunks.extend(chunks)  # each chunk is (filename, chunk_text)

    # Select backend
    if settings.VECTOR_BACKEND == "faiss":
        from src.core.embeddings import FAISSEmbeddingStore as EmbeddingStore
    elif settings.VECTOR_BACKEND == "pinecone":
        from src.core.pinecone_store import PineconeEmbeddingStore as EmbeddingStore
    else:
        raise ValueError("Unsupported backend")

    store = EmbeddingStore(model_name=settings.MODEL_NAME)
    store.build_index(all_chunks)  # all_chunks = [(filename, chunk)]
    retriever = Retriever(store)
    return RAGAgent(retriever)
