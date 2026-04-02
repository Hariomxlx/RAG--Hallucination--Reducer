import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

class HallucinationDetector:
    """Class to detect possible hallucinations by comparing answer and context."""
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def analyze(self, answer: str, context: str):
        """Calculates grounding score between answer and retrieved documents."""
        # Simple similarity check
        # A more advanced check would use NLI or entailment models
        
        # We'll encode the answer and the whole context string
        answer_emb = self.model.encode([answer])
        context_emb = self.model.encode([context])
        
        score = cosine_similarity(answer_emb, context_emb)[0][0]
        
        # Convert to 0-100 range
        confidence = float(np.clip(score * 100, 0, 100))
        
        # Simple thresholding
        if confidence > 80:
            status = "Grounded ✅"
        elif confidence > 60:
            status = "Partially Grounded ⚠️"
        else:
            status = "Possible Hallucination ⚠️"
            
        return status, round(confidence, 2)
