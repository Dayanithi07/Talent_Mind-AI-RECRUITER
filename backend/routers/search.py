from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from pydantic import BaseModel
from typing import List
from backend.database import get_db
from backend.models.candidate import Candidate
from backend.schemas.candidate import CandidateResponse
from backend.ai.module_registry import get_ai_registry
from backend.config import settings
import os

router = APIRouter(prefix="/search", tags=["Search"])

class SearchRequest(BaseModel):
    query: str
    top_k: int = 10

class SearchResultItem(BaseModel):
    similarity_score: float
    candidate: CandidateResponse

@router.post("", response_model=List[SearchResultItem])
async def semantic_search(
    req: SearchRequest,
    db: AsyncSession = Depends(get_db)
):
    if not req.query.strip():
        raise HTTPException(status_code=400, detail="Search query cannot be empty")
        
    try:
        # 1. Generate search query embedding
        registry = get_ai_registry()
        embedder = registry.get_embedder()
        query_vector = embedder.embed_text(req.query)
        
        # 2. Search FAISS index
        vstore = registry.get_vector_store()
        
        # Make sure vector store is loaded if it has keys but not loaded in memory
        index_path = os.path.join(settings.INDEX_DIR, "candidates.idx")
        if not vstore.keys and os.path.exists(index_path):
            vstore.load(index_path)
            
        top_matches = vstore.search(query_vector, top_k=req.top_k)
        
        if not top_matches:
            return []
            
        candidate_ids = [cid for cid, _ in top_matches]
        scores_map = {cid: score for cid, score in top_matches}
        
        # 3. Retrieve Candidate details from DB
        cand_res = await db.execute(
            select(Candidate)
            .filter(Candidate.id.in_(candidate_ids))
            .options(
                selectinload(Candidate.skills),
                selectinload(Candidate.experiences),
                selectinload(Candidate.behavior_signals)
            )
        )
        candidates = cand_res.scalars().all()
        
        # Build response items
        results = []
        for cand in candidates:
            results.append(SearchResultItem(
                similarity_score=scores_map.get(cand.id, 0.5),
                candidate=CandidateResponse.from_attributes(cand)
            ))
            
        # Re-sort list by score descending (since DB query returns them unsorted)
        results.sort(key=lambda x: x.similarity_score, reverse=True)
        return results
        
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Semantic search failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))
