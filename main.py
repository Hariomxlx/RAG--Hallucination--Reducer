import os
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List
from retriever import RAGRetriever
from generator import RAGGenerator
from hallucination import HallucinationDetector
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load env variables for OpenAI API Key
load_dotenv()

app = FastAPI(title="RAG Hallucination Reducer API")

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG Components
# Path to sample documents
DOCS_PATH = os.path.join(os.path.dirname(__file__), "data.txt")

# Check if data.txt exists, if not create it with some sample data
if not os.path.exists(DOCS_PATH):
    with open(DOCS_PATH, "w") as f:
        f.write("Antigravity AI is a powerful assistant developed by Google Deepmind.\n")
        f.write("RAG stands for Retrieval-Augmented Generation, a technique to ground LLMs in external data.\n")
        f.write("FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.8+.\n")
        f.write("The sentence-transformers library provides state-of-the-art embeddings for text-similarity search.\n")
        f.write("FAISS (Facebook AI Similarity Search) is a library for efficient similarity search and clustering of dense vectors.\n")
        f.write("Hallucinations in LLMs are responses that are factually incorrect or ungrounded in the source documents.\n")
        f.write("The all-MiniLM-L6-v2 model is a compact and efficient sentence transformer for embedding generation.\n")
        f.write("Cosine similarity is a measure of similarity between two non-zero vectors of an inner product space.\n")

retriever = RAGRetriever(DOCS_PATH)
generator = RAGGenerator()
detector = HallucinationDetector()

class RAGResponse(BaseModel):
    query: str
    retrieved_docs: List[str]
    answer: str
    hallucination_status: str
    confidence_score: float

@app.get("/ask", response_model=RAGResponse)
async def ask_question(query: str = Query(..., description="The query to ask the AI")):
    try:
        # 1. Retrieve top-k documents
        docs = retriever.retrieve(query, k=3)
        context = "\n".join(docs)
        
        # 2. Generate Grounded Answer
        answer = generator.generate(query, context)
        
        # 3. Detect Hallucination
        status, score = detector.analyze(answer, context)
        
        return {
            "query": query,
            "retrieved_docs": docs,
            "answer": answer,
            "hallucination_status": status,
            "confidence_score": score
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
