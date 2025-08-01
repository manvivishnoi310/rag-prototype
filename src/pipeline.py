from pathlib import Path
from src.utils.chunking import chunk_text
from src.utils.document_loader import load_document
from src.core.pinecone_store import PineconeEmbeddingStore  # ✅ correct import
from src.config.settings import settings

def process_and_store_documents(file_path: str):
    doc_id = Path(file_path).stem
    content = load_document(file_path)

    chunks = chunk_text([(doc_id, content)])  # ✅ FIXED
    print(f"[DEBUG] chunks = {chunks[:2]}")
    print(f"[DEBUG] type(chunks[0]) = {type(chunks[0])}")

    store = PineconeEmbeddingStore(settings.EMBED_MODEL)
    store.build_index(chunks)  # ✅ already in (doc_id, chunk) format

