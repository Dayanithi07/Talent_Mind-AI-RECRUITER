from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from backend.schemas.candidate import CandidateResponse

class ScoreBreakdown(BaseModel):
    skill_match: float
    experience_match: float
    project_relevance: float
    domain_match: float
    career_growth: float
    behavior_signals: float
    education: float
    semantic_similarity: float

class RankingResultResponse(BaseModel):
    id: int
    job_id: int
    candidate_id: int
    rank: Optional[int] = None
    overall_score: float
    
    # Detail scores
    semantic_score: float
    technical_score: float
    experience_score: float
    behavior_score: float
    projects_score: float
    domain_score: float
    education_score: float
    
    strengths: Optional[List[str]] = None
    weaknesses: Optional[List[str]] = None
    reasoning: Optional[str] = None
    confidence: float
    
    # Bonus details
    skill_gap_analysis: Optional[Dict[str, Any]] = None
    interview_questions: Optional[List[str]] = None
    resume_improvements: Optional[List[str]] = None
    
    created_at: datetime
    candidate: CandidateResponse

    class Config:
        from_attributes = True

class RankingRequest(BaseModel):
    job_id: int
    candidate_ids: Optional[List[int]] = None # Optional; if none, ranks all candidates
