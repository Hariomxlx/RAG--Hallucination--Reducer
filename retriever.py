import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class RAGRetriever:
    """Class to handle document chunking, embedding generation, and vector search."""
    def __init__(self, docs_path: str, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.docs = []
        self._load_and_chunk(docs_path)
        self._build_index()

    def _load_and_chunk(self, docs_path: str):
        """Loads and chunks text files into basic sentences or paragraphs."""
        if os.path.exists(docs_path):
            with open(docs_path, "r") as f:
                content = f.read()
                # Basic chunking by newline for this example
                self.docs = [line.strip() for line in content.split("\n") if line.strip()]
        else:
            # Fallback sample data if file doesn't exist
            self.docs = ["Antigravity is a coding assistant.", "RAG is retrieval-augmented generation."]

    def _build_index(self):
        """Generates embeddings and builds the FAISS index."""
        embeddings = self.model.encode(self.docs)
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings).astype('float32'))

    def retrieve(self, query: str, k: int = 3):
        """Retrieves top-k relevant documents for the query."""
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding).astype('float32'), k)
        
        # Guard for index out of bounds
        results = []
        for idx in indices[0]:
            if 0 <= idx < len(self.docs):
                results.append(self.docs[idx])
        return results
