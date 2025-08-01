from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
import shutil
import os

from src.main import init_rag_system
from src.pipeline import process_and_store_documents  # assumes you have a pipeline like this

# Constants
CORPUS_DIR = "sample_corpus"

# App and RAG init
app = FastAPI()
rag_agent = init_rag_system()

# Base query schema
class QueryRequest(BaseModel):
    query: str

@app.get("/")
def root():
    return {"message": "RAG API is running!"}

@app.post("/query")
def ask_query(request: QueryRequest):
    try:
        response = rag_agent.answer(request.query)
        return {"answer": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ✅ New Upload Endpoint
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Step 1: Save file
        file_path = os.path.join(CORPUS_DIR, file.filename)
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # Step 2: Process file
        process_and_store_documents(file_path)

        return {"message": f"File '{file.filename}' uploaded and processed successfully."}
    except Exception as e:
        print(f"[ERROR] Upload failed: {e}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")
