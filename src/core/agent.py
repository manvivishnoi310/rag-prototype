import os
import google.generativeai as genai
from dotenv import load_dotenv
from src.utils.logging import log_info
from src.utils.semantic_cache import SemanticCache

# ✅ Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Gemini vision model (used correctly below)
vision_model = genai.GenerativeModel("gemini-1.5-pro")


class RAGAgent:
    def __init__(self, retriever):
        self.retriever = retriever
        self.cache = SemanticCache()

    def answer(self, query: str):
        try:
            # 🔁 1. Check cache
            cached = self.cache.get(query)
            if cached:
                log_info("⚡️ Answer from cache.")
                return cached

            # 🔍 2. Retrieve relevant documents
            docs = self.retriever.retrieve(query)
            if not docs:
                return "No relevant documents found."

            # ✅ Extract 'text' from ScoredVector.metadata
            context = "\n".join([doc.metadata.get("text", "") for doc in docs])

            # 🧠 Build Gemini prompt
            prompt = f"""Use only the context below to answer the question.
If the answer is not in the context, reply with "I don't know."

Context:
{context}

Question: {query}"""

            log_info("🧠 Generating answer using Gemini...")
            response = vision_model.generate_content(prompt)
            answer = response.text

            # 💾 3. Save to cache
            self.cache.add(query, answer)
            return answer

        except Exception as e:
            log_info(f"❌ Error while answering: {str(e)}")
            return f"Error while answering: {str(e)}"
