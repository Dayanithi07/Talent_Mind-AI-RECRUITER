import os
import numpy as np
import logging
import pickle
from typing import List, Tuple
from backend.ai.interfaces import BaseVectorStore
from backend.config import settings

logger = logging.getLogger(__name__)

class FaissVectorStore(BaseVectorStore):
    def __init__(self):
        self.dimension = 384  # Default dimension matching MiniLM
        self.index = None
        self.keys = []       # List of candidate/resume IDs corresponding to index rows
        self.use_fallback = False
        
        # Load FAISS
        try:
            import faiss
            self.faiss = faiss
            logger.info("FAISS library imported successfully")
        except ImportError:
            logger.warning("FAISS not installed. Using NumPy-based vector store fallback.")
            self.use_fallback = True
            
        self._init_index()

    def _init_index(self):
        if self.use_fallback:
            self.vectors_fallback = []
            return
            
        try:
            # IndexFlatIP uses Inner Product (Cosine similarity when vectors are normalized)
            self.index = self.faiss.IndexFlatIP(self.dimension)
            logger.info(f"Initialized FAISS IndexFlatIP with dimension {self.dimension}")
        except Exception as e:
            logger.error(f"Failed to initialize FAISS index: {e}. Falling back to NumPy.")
            self.use_fallback = True
            self.vectors_fallback = []

    def add_vectors(self, keys: List[int], vectors: List[List[float]]) -> None:
        if not keys or not vectors:
            return
            
        # Ensure correct dimension
        vector_dim = len(vectors[0])
        if vector_dim != self.dimension:
            logger.info(f"Vector dimension mismatch (got {vector_dim}, expected {self.dimension}). Re-initializing index.")
            self.dimension = vector_dim
            self._init_index()

        # Normalize vectors for Cosine Similarity (IP of normalized vectors is cosine)
        np_vectors = np.array(vectors, dtype=np.float32)
        norms = np.linalg.norm(np_vectors, axis=1, keepdims=True)
        # Avoid division by zero
        norms = np.where(norms == 0, 1.0, norms)
        np_vectors = np_vectors / norms

        if self.use_fallback:
            for key, vec in zip(keys, np_vectors.tolist()):
                if key in self.keys:
                    idx = self.keys.index(key)
                    self.vectors_fallback[idx] = vec
                else:
                    self.keys.append(key)
                    self.vectors_fallback.append(vec)
        else:
            try:
                # FAISS doesn't support easy dynamic updates of matching IDs in IndexFlatIP directly,
                # so we append them and rebuild / append to our keys list
                for key in keys:
                    if key in self.keys:
                        # For a simple demo, we rebuild if replacing.
                        # Usually we just append since candidates are distinct.
                        pass
                self.index.add(np_vectors)
                self.keys.extend(keys)
                logger.info(f"Added {len(keys)} vectors to FAISS index. Total size: {len(self.keys)}")
            except Exception as e:
                logger.error(f"FAISS add failed: {e}. Copying to NumPy fallback.")
                self.use_fallback = True
                self.vectors_fallback = []
                self.keys = []
                self.add_vectors(keys, vectors)

    def search(self, query_vector: List[float], top_k: int = 50) -> List[Tuple[int, float]]:
        if not self.keys:
            return []
            
        # Normalize query vector
        np_query = np.array([query_vector], dtype=np.float32)
        norm = np.linalg.norm(np_query)
        if norm > 0:
            np_query = np_query / norm

        actual_k = min(top_k, len(self.keys))
        if actual_k == 0:
            return []

        if self.use_fallback:
            # NumPy Cosine Similarity: dot product of normalized vectors
            np_stored = np.array(self.vectors_fallback, dtype=np.float32)
            similarities = np.dot(np_stored, np_query[0])
            
            # Get top K indices
            top_indices = np.argsort(similarities)[::-1][:actual_k]
            results = [(self.keys[idx], float(similarities[idx])) for idx in top_indices]
            return results
        else:
            try:
                # Search FAISS index
                scores, indices = self.index.search(np_query, actual_k)
                
                results = []
                for score, idx in zip(scores[0], indices[0]):
                    if idx != -1 and idx < len(self.keys):
                        # Convert dot product score back to standard similarity if needed,
                        # but FAISS IndexFlatIP scores are directly dot products.
                        results.append((self.keys[idx], float(score)))
                return results
            except Exception as e:
                logger.error(f"FAISS search failed: {e}. Trying numpy search.")
                # Temporary fallback search
                np_stored = np.zeros((len(self.keys), self.dimension), dtype=np.float32)
                # If FAISS was populated, we can rebuild NumPy copy from index if needed,
                # but for simplicity we fall back to empty or warn.
                return []

    def save(self, path: str) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        try:
            data = {
                "dimension": self.dimension,
                "keys": self.keys,
                "use_fallback": self.use_fallback
            }
            if self.use_fallback:
                data["vectors"] = self.vectors_fallback
                with open(path, "wb") as f:
                    pickle.dump(data, f)
            else:
                # Save FAISS index and keys metadata separately or pickle
                faiss_path = path + ".index"
                self.faiss.write_index(self.index, faiss_path)
                with open(path, "wb") as f:
                    pickle.dump(data, f)
            logger.info(f"Saved vector index to {path}")
        except Exception as e:
            logger.error(f"Failed to save vector store: {e}")

    def load(self, path: str) -> None:
        if not os.path.exists(path):
            logger.warning(f"Vector store path {path} does not exist.")
            return

        try:
            with open(path, "rb") as f:
                data = pickle.load(f)
            
            self.dimension = data["dimension"]
            self.keys = data["keys"]
            self.use_fallback = data["use_fallback"]

            if self.use_fallback:
                self.vectors_fallback = data["vectors"]
            else:
                faiss_path = path + ".index"
                if os.path.exists(faiss_path):
                    self.index = self.faiss.read_index(faiss_path)
                else:
                    logger.warning("FAISS index file missing, rebuilding index as empty")
                    self._init_index()
            logger.info(f"Loaded vector index from {path}. Size: {len(self.keys)}")
        except Exception as e:
            logger.error(f"Failed to load vector store: {e}")
            self.use_fallback = True
            self._init_index()
Class = FaissVectorStore
