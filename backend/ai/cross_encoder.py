import logging
from typing import List, Dict, Any, Tuple
from backend.ai.interfaces import BaseReranker
from backend.config import settings

logger = logging.getLogger(__name__)

class SentenceTransformerReranker(BaseReranker):
    def __init__(self):
        self.model = None
        self.model_name = settings.CROSS_ENCODER_MODEL
        
        try:
            from sentence_transformers import CrossEncoder
            logger.info(f"Loading cross-encoder model: {self.model_name}")
            self.model = CrossEncoder(self.model_name)
        except Exception as e:
            logger.error(f"Failed to load cross-encoder {self.model_name}: {e}. Initializing heuristic reranker fallback.")
            self.model = None

    def rerank(self, query: str, documents: List[Dict[str, Any]], top_k: int = 50) -> List[Tuple[Dict[str, Any], float]]:
        if not documents:
            return []

        # Cap the count to top_k
        docs_to_rerank = documents[:top_k]
        
        if self.model is not None:
            try:
                # Prepare inputs: pairs of (query, document_text)
                pairs = []
                for doc in docs_to_rerank:
                    # Construct rich text description of candidate for cross encoder
                    doc_text = self._build_document_representation(doc)
                    pairs.append([query, doc_text])
                
                # Predict scores
                scores = self.model.predict(pairs)
                
                # Zip and sort by score descending
                ranked_docs = []
                for doc, score in zip(docs_to_rerank, scores):
                    # Normalize score to approx 0-1 range (cross-encoders typically return raw logits)
                    # Sigmoid function handles logit scaling
                    normalized_score = 1.0 / (1.0 + 2.71828 ** (-float(score)))
                    ranked_docs.append((doc, normalized_score))
                
                ranked_docs.sort(key=lambda x: x[1], reverse=True)
                return ranked_docs
            except Exception as e:
                logger.error(f"Cross-encoder inference failed: {e}. Falling back to heuristic scoring.")

        # Heuristic scoring fallback
        return self._heuristic_rerank(query, docs_to_rerank)

    def _build_document_representation(self, doc: Dict[str, Any]) -> str:
        # Build text string containing candidate details for matching
        skills_str = ", ".join(doc.get("top_skills", []))
        summary = doc.get("summary", "")
        experience = f"{doc.get('overall_experience_years', 0)} years of experience"
        
        repr_text = f"Skills: {skills_str}. Summary: {summary}. Experience: {experience}."
        return repr_text

    def _heuristic_rerank(self, query: str, documents: List[Dict[str, Any]]) -> List[Tuple[Dict[str, Any], float]]:
        ranked = []
        query_words = set(query.lower().split())
        
        for doc in documents:
            doc_text = self._build_document_representation(doc).lower()
            # Calculate word intersection ratio
            matches = sum(1 for w in query_words if w in doc_text)
            score = (matches / len(query_words)) if query_words else 0.5
            
            # Boost score slightly if they have more experience
            exp_boost = min(doc.get("overall_experience_years", 0) * 0.02, 0.2)
            final_score = min(0.95, score + exp_boost)
            ranked.append((doc, float(final_score)))
            
        ranked.sort(key=lambda x: x[1], reverse=True)
        return ranked
