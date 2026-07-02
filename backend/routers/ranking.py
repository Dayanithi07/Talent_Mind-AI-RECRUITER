from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from backend.database import get_db
from backend.schemas.ranking import RankingResultResponse, RankingRequest
from backend.services.ranking_service import RankingService

router = APIRouter(prefix="/ranking", tags=["Ranking"])
ranking_service = RankingService()

@router.post("", response_model=List[RankingResultResponse])
async def generate_job_ranking(
    req: RankingRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        return await ranking_service.generate_ranking(db, req.job_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        import logging
        logging.getLogger(__name__).error(f"Ranking generation failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Ranking pipeline error: {str(e)}")

@router.get("/{job_id}", response_model=List[RankingResultResponse])
async def get_job_ranking(
    job_id: int,
    db: AsyncSession = Depends(get_db)
):
    results = await ranking_service.get_ranking_results(db, job_id)
    # If no results generated yet, generate them on the fly
    if not results:
        try:
            results = await ranking_service.generate_ranking(db, job_id)
        except ValueError as e:
            raise HTTPException(status_code=404, detail=str(e))
    return results
