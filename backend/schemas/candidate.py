from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class SkillBase(BaseModel):
    name: str
    years: int
    proficiency: Optional[str] = None
    category: Optional[str] = None

    class Config:
        from_attributes = True

class ExperienceBase(BaseModel):
    company: str
    title: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    is_current: bool = False
    description: Optional[str] = None
    duration_months: int = 0

    class Config:
        from_attributes = True

class BehaviorSignalBase(BaseModel):
    signal_type: str
    score: float
    description: Optional[str] = None
    source: Optional[str] = None

    class Config:
        from_attributes = True

class CandidateBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    location: Optional[str] = None
    github_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    summary: Optional[str] = None
    overall_experience_years: int = 0
    education_level: Optional[str] = None

class CandidateCreate(CandidateBase):
    pass

class CandidateResponse(CandidateBase):
    id: int
    top_skills: Optional[List[str]] = None
    created_at: datetime
    skills: List[SkillBase] = []
    experiences: List[ExperienceBase] = []
    behavior_signals: List[BehaviorSignalBase] = []

    class Config:
        from_attributes = True
