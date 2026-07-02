from sqlalchemy import Column, Integer, Float, Text, ForeignKey, JSON, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class RankingResult(Base):
    __tablename__ = "ranking_results"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey("jobs.id", ondelete="CASCADE"), nullable=False)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    
    rank = Column(Integer, nullable=True)
    overall_score = Column(Float, nullable=False)
    semantic_score = Column(Float, default=0.0)
    technical_score = Column(Float, default=0.0)
    experience_score = Column(Float, default=0.0)
    behavior_score = Column(Float, default=0.0)
    projects_score = Column(Float, default=0.0)
    domain_score = Column(Float, default=0.0)
    education_score = Column(Float, default=0.0)
    
    strengths = Column(JSON, nullable=True) # List of strings
    weaknesses = Column(JSON, nullable=True) # List of strings
    reasoning = Column(Text, nullable=True)
    confidence = Column(Float, default=0.0) # 0 to 1
    
    # Bonus details
    skill_gap_analysis = Column(JSON, nullable=True)
    interview_questions = Column(JSON, nullable=True)
    resume_improvements = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    job = relationship("Job", back_populates="ranking_results")
    candidate = relationship("Candidate", back_populates="ranking_results")
