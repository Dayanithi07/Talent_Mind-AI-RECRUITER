import numpy as np
import logging
from typing import List
from backend.ai.interfaces import BaseEmbedder
from backend.config import settings

logger = logging.getLogger(__name__)

class SentenceTransformerEmbedder(BaseEmbedder):
    def __init__(self):
        self.model = None
        self.model_name = settings.EMBEDDING_MODEL
        
        # Try loading primary model
        try:
            from sentence_transformers import SentenceTransformer
            logger.info(f"Loading primary embedding model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
        except Exception as e:
            logger.warning(f"Failed to load primary embedding model {self.model_name}: {e}. Trying fallback.")
            
            # Try loading fallback model
            try:
                from sentence_transformers import SentenceTransformer
                self.model_name = settings.EMBEDDING_FALLBACK
                logger.info(f"Loading fallback embedding model: {self.model_name}")
                self.model = SentenceTransformer(self.model_name)
            except Exception as fe:
                logger.error(f"Failed to load fallback embedding model {self.model_name}: {fe}. Initializing Mock Embedder.")
                self.model = None

    def embed_text(self, text: str) -> List[float]:
        if not text:
            return [0.0] * 384  # Default MiniLM size
        
        if self.model is not None:
            try:
                embedding = self.model.encode(text, convert_to_numpy=True)
                return embedding.tolist()
            except Exception as e:
                logger.error(f"Error during embedding generation: {e}. Falling back to mock vector.")
        
        # Mock embedding (deterministic hash based mock vector)
        return self._generate_mock_vector(text)

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        if not texts:
            return []
        
        if self.model is not None:
            try:
                embeddings = self.model.encode(texts, convert_to_numpy=True)
                return embeddings.tolist()
            except Exception as e:
                logger.error(f"Error during batch embedding generation: {e}. Falling back to mock vectors.")
        
        return [self._generate_mock_vector(t) for t in texts]

    def _generate_mock_vector(self, text: str, dimension: int = 384) -> List[float]:
        # Generate deterministic mock vector based on string hash
        val = sum(ord(c) for c in text)
        np.random.seed(val % 2**32)
        vector = np.random.randn(dimension)
        # Normalize vector to unit length
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        return vector.tolist()
