from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True, nullable=False)
    last_name = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String, nullable=True)
    location = Column(String, nullable=True)
    
    github_url = Column(String, nullable=True)
    linkedin_url = Column(String, nullable=True)
    summary = Column(Text, nullable=True)
    overall_experience_years = Column(Integer, default=0)
    education_level = Column(String, nullable=True)
    top_skills = Column(JSON, nullable=True) # Cache of top skills as list
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    resumes = relationship("Resume", back_populates="candidate", cascade="all, delete-orphan")
    skills = relationship("Skill", back_populates="candidate", cascade="all, delete-orphan")
    experiences = relationship("Experience", back_populates="candidate", cascade="all, delete-orphan")
    behavior_signals = relationship("BehaviorSignal", back_populates="candidate", cascade="all, delete-orphan")
    ranking_results = relationship("RankingResult", back_populates="candidate", cascade="all, delete-orphan")
