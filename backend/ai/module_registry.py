import logging
from backend.config import settings
from backend.ai.interfaces import BaseEmbedder, BaseLLM, BaseReranker, BaseVectorStore, BaseParser, BaseScorer

logger = logging.getLogger(__name__)

class AIModuleRegistry:
    _instance = None
    
    def __init__(self):
        self._embedder = None
        self._llm = None
        self._reranker = None
        self._vector_store = None
        self._parser = None
        self._scorer = None

    @classmethod
    def get_instance(cls) -> "AIModuleRegistry":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def get_embedder(self) -> BaseEmbedder:
        if self._embedder is None:
            from backend.ai.embedding_generator import SentenceTransformerEmbedder
            logger.info("Instantiating SentenceTransformerEmbedder")
            self._embedder = SentenceTransformerEmbedder()
        return self._embedder

    def get_llm(self) -> BaseLLM:
        if self._llm is None:
            from backend.ai.job_understanding import JobUnderstandingModule
            logger.info("Instantiating JobUnderstandingModule")
            self._llm = JobUnderstandingModule()
        return self._llm

    def get_reranker(self) -> BaseReranker:
        if self._reranker is None:
            from backend.ai.cross_encoder import SentenceTransformerReranker
            logger.info("Instantiating SentenceTransformerReranker")
            self._reranker = SentenceTransformerReranker()
        return self._reranker

    def get_vector_store(self) -> BaseVectorStore:
        if self._vector_store is None:
            from backend.ai.vector_search import FaissVectorStore
            logger.info("Instantiating FaissVectorStore")
            self._vector_store = FaissVectorStore()
        return self._vector_store

    def get_parser(self) -> BaseParser:
        if self._parser is None:
            from backend.ai.resume_parser import ResumeParserModule
            logger.info("Instantiating ResumeParserModule")
            self._parser = ResumeParserModule()
        return self._parser

    def get_scorer(self) -> BaseScorer:
        if self._scorer is None:
            from backend.ai.scoring_engine import WeightedScoringEngine
            logger.info("Instantiating WeightedScoringEngine")
            self._scorer = WeightedScoringEngine()
        return self._scorer

# Global DI Accessor
def get_ai_registry() -> AIModuleRegistry:
    return AIModuleRegistry.get_instance()
