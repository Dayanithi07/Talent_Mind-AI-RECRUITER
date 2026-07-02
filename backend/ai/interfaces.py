from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional, Tuple

class BaseEmbedder(ABC):
    @abstractmethod
    def embed_text(self, text: str) -> List[float]:
        pass

    @abstractmethod
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        pass


class BaseLLM(ABC):
    @abstractmethod
    def analyze_job(self, jd_text: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    def generate_explanation(self, candidate_summary: str, jd_summary: str) -> Dict[str, Any]:
        pass

    @abstractmethod
    def generate_interview_questions(self, candidate_skills: List[str], jd_skills: List[str]) -> List[str]:
        pass

    @abstractmethod
    def generate_resume_suggestions(self, candidate_data: Dict[str, Any], jd_skills: List[str]) -> List[str]:
        pass


class BaseReranker(ABC):
    @abstractmethod
    def rerank(self, query: str, documents: List[Dict[str, Any]], top_k: int = 50) -> List[Tuple[Dict[str, Any], float]]:
        pass


class BaseVectorStore(ABC):
    @abstractmethod
    def add_vectors(self, keys: List[int], vectors: List[List[float]]) -> None:
        pass

    @abstractmethod
    def search(self, query_vector: List[float], top_k: int = 50) -> List[Tuple[int, float]]:
        pass

    @abstractmethod
    def save(self, path: str) -> None:
        pass

    @abstractmethod
    def load(self, path: str) -> None:
        pass


class BaseParser(ABC):
    @abstractmethod
    def parse_resume(self, file_path: str) -> Dict[str, Any]:
        pass


class BaseScorer(ABC):
    @abstractmethod
    def calculate_score(self, candidate_data: Dict[str, Any], job_data: Dict[str, Any], semantic_score: float) -> Dict[str, Any]:
        pass
