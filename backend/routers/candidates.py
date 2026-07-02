from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import List
from backend.database import get_db
from backend.models.candidate import Candidate
from backend.schemas.candidate import CandidateResponse
from backend.services.resume_service import ResumeService

router = APIRouter(prefix="/candidates", tags=["Candidates"])
resume_service = ResumeService()

@router.get("", response_model=List[CandidateResponse])
async def list_candidates(db: AsyncSession = Depends(get_db)):
    # Eager load relationships to avoid lazy loading issues
    result = await db.execute(
        select(Candidate)
        .options(
            selectinload(Candidate.skills),
            selectinload(Candidate.experiences),
            selectinload(Candidate.behavior_signals)
        )
        .order_by(Candidate.created_at.desc())
    )
    return result.scalars().all()

@router.get("/{candidate_id}", response_model=CandidateResponse)
async def get_candidate(candidate_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Candidate)
        .filter(Candidate.id == candidate_id)
        .options(
            selectinload(Candidate.skills),
            selectinload(Candidate.experiences),
            selectinload(Candidate.behavior_signals)
        )
    )
    candidate = result.scalars().first()
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate
