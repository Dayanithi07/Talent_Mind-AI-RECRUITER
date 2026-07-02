from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base

class BehaviorSignal(Base):
    __tablename__ = "behavior_signals"

    id = Column(Integer, primary_key=True, index=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id", ondelete="CASCADE"), nullable=False)
    signal_type = Column(String, index=True, nullable=False) # e.g. open_source, leadership, growth, certification
    score = Column(Float, default=0.0)                         # 0 to 100
    description = Column(String, nullable=True)
    source = Column(String, nullable=True)                     # github, linkedin, resume

    # Relationships
    candidate = relationship("Candidate", back_populates="behavior_signals")
