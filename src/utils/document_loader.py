import os
from PyPDF2 import PdfReader
from PIL import Image
import pytesseract

def extract_text_from_image(image_path: str) -> str:
    image = Image.open(image_path)
    return pytesseract.image_to_string(image)

def load_documents(folder_path: str):
    """Load all supported documents from a folder."""
    documents = []
    for filename in os.listdir(folder_path):
        path = os.path.join(folder_path, filename)
        if filename.endswith((".txt", ".md")):
            with open(path, "r", encoding="utf-8") as f:
                documents.append((filename, f.read()))
        elif filename.endswith(".pdf"):
            reader = PdfReader(path)
            text = " ".join(page.extract_text() for page in reader.pages if page.extract_text())
            documents.append((filename, text))
        elif filename.lower().endswith((".png", ".jpg", ".jpeg")):
            text = extract_text_from_image(path)
            documents.append((filename, text))
    return documents

def load_document(file_path: str) -> str:
    ext = file_path.lower().split(".")[-1]
    if ext in ["txt", "md"]:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    elif ext == "pdf":
        reader = PdfReader(file_path)
        return " ".join(page.extract_text() for page in reader.pages if page.extract_text())
    elif ext in ["png", "jpg", "jpeg"]:
        return extract_text_from_image(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
