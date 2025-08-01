from src.main import init_rag_system

def demo():
    agent = init_rag_system()
    test_questions = [
        "What is the main purpose of the document?",
        "How do I configure logging?",
        "What’s the difference between FAISS and Pinecone?",
        "What happens if there’s no match?",
        "Explain multi-step reasoning in RAG setup."
    ]
    for q in test_questions:
        print(f"\nQ: {q}\nA: {agent.answer(q)}\n{'-'*40}")

if __name__ == "__main__":
    demo()
