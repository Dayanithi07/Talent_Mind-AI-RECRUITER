from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class JobBase(BaseModel):
    title: str
    department: Optional[str] = None
    description: str

class JobCreate(JobBase):
    pass

class JobResponse(JobBase):
    id: int
    skills: Optional[List[str]] = None
    soft_skills: Optional[List[str]] = None
    tech_stack: Optional[List[str]] = None
    responsibilities: Optional[List[str]] = None
    experience_years: int
    education: Optional[str] = None
    domain: Optional[str] = None
    location: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
