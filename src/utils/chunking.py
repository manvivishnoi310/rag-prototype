from typing import List, Tuple

def chunk_text(docs: List[Tuple[str, str]], chunk_size: int = 500, overlap: int = 100) -> List[Tuple[str, str]]:
    chunks = []
    for filename, doc in docs:
        words = doc.split()
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append((filename, chunk))
    return chunks