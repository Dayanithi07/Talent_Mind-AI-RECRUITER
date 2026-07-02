from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base

class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    name = Column(String, index=True, nullable=False)
    years = Column(Integer, default=0)
    proficiency = Column(String, nullable=True) # Expert, Intermediate, Beginner
    category = Column(String, nullable=True)    # technical, soft, domain

    # Relationships
    candidate = relationship("Candidate", back_populates="skills")
