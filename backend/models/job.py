from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    department = Column(String, nullable=True)
    description = Column(Text, nullable=False)
    
    # AI Parsed fields
    skills = Column(JSON, nullable=True)          # List of strings
    soft_skills = Column(JSON, nullable=True)     # List of strings
    tech_stack = Column(JSON, nullable=True)      # List of strings
    responsibilities = Column(JSON, nullable=True)# List of strings
    experience_years = Column(Integer, default=0)
    education = Column(String, nullable=True)
    domain = Column(String, nullable=True)
    location = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    ranking_results = relationship("RankingResult", back_populates="job", cascade="all, delete-orphan")
