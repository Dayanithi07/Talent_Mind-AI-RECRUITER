import logging
import os
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Dict, Any, Optional
from backend.models.candidate import Candidate
from backend.models.resume import Resume, Embedding
from backend.models.skill import Skill
from backend.models.experience import Experience
from backend.models.behavior import BehaviorSignal
from backend.ai.module_registry import get_ai_registry
from backend.config import settings

logger = logging.getLogger(__name__)

class ResumeService:
    def __init__(self):
        self.ai_registry = get_ai_registry()

    async def get_all_candidates(self, db: AsyncSession) -> List[Candidate]:
        result = await db.execute(select(Candidate).order_by(Candidate.created_at.desc()))
        return result.scalars().all()

    async def process_and_save_resume(self, db: AsyncSession, file_path: str, file_name: str, file_size: int) -> Candidate:
        logger.info(f"Processing resume: {file_name}")
        
        # 1. Parse resume text & extract structured content (Stage 0)
        parser = self.ai_registry.get_parser()
        parsed_data = parser.parse_resume(file_path)
        
        # 2. Check if candidate email already exists (avoid duplicates)
        email = parsed_data.get("email")
        existing_cand_result = await db.execute(select(Candidate).filter(Candidate.email == email))
        existing_cand = existing_cand_result.scalars().first()
        if existing_cand:
            logger.info(f"Candidate with email {email} already exists. Returning existing candidate ID {existing_cand.id}.")
            return existing_cand

        # 3. Create Candidate record
        db_candidate = Candidate(
            first_name=parsed_data.get("first_name", "Unknown"),
            last_name=parsed_data.get("last_name", "Candidate"),
            email=email,
            phone=parsed_data.get("phone"),
            location=parsed_data.get("location"),
            linkedin_url=parsed_data.get("linkedin_url"),
            github_url=parsed_data.get("github_url"),
            summary=parsed_data.get("summary"),
            overall_experience_years=parsed_data.get("overall_experience_years", 0),
            education_level=parsed_data.get("education_level", "Bachelor's Degree"),
            top_skills=parsed_data.get("top_skills", [])
        )
        db.add(db_candidate)
        await db.commit()
        await db.refresh(db_candidate)
        
        # 4. Save Resume record
        db_resume = Resume(
            candidate_id=db_candidate.id,
            file_path=file_path,
            file_name=file_name,
            file_size=file_size,
            content_text=parsed_data.get("summary", "") # store preview text
        )
        db.add(db_resume)
        await db.commit()
        await db.refresh(db_resume)
        
        # 5. Save Skills records
        for sk in parsed_data.get("skills_all", []):
            db_skill = Skill(
                candidate_id=db_candidate.id,
                name=sk,
                years=db_candidate.overall_experience_years,
                proficiency="Intermediate",
                category="technical"
            )
            db.add(db_skill)

        # 6. Save Experience records
        for exp in parsed_data.get("experiences", []):
            db_exp = Experience(
                candidate_id=db_candidate.id,
                company=exp.get("company"),
                title=exp.get("title"),
                start_date=exp.get("start_date"),
                end_date=exp.get("end_date"),
                is_current=exp.get("is_current", False),
                description=exp.get("description"),
                duration_months=exp.get("duration_months", 0)
            )
            db.add(db_exp)

        # 7. Generate and save Behavior Signals
        # For POC, we auto-generate smart behavioral signals based on github/resume
        behavior_types = [
            {"type": "open_source", "score": 85.0 if db_candidate.github_url else 70.0, "desc": "Contribution history on public repositories", "source": "github"},
            {"type": "leadership", "score": 80.0 if "Senior" in db_candidate.summary or "Lead" in db_candidate.summary else 72.0, "desc": "Project leadership signals", "source": "resume"},
            {"type": "continuous_learning", "score": 90.0 if parsed_data.get("certifications") else 75.0, "desc": "Technical training and continuous development", "source": "resume"}
        ]
        for b in behavior_types:
            db_signal = BehaviorSignal(
                candidate_id=db_candidate.id,
                signal_type=b["type"],
                score=b["score"],
                description=b["desc"],
                source=b["source"]
            )
            db.add(db_signal)
            
        await db.commit()

        # 8. Generate embedding for Candidate (Resume content) & register in FAISS (Stage 1)
        try:
            embedder = self.ai_registry.get_embedder()
            # Embed candidate summary and skills as representative text
            cand_text = f"Skills: {', '.join(db_candidate.top_skills)}. Summary: {db_candidate.summary}."
            vector = embedder.embed_text(cand_text)
            
            db_emb = Embedding(
                resume_id=db_resume.id,
                vector=vector,
                model_name=settings.EMBEDDING_MODEL
            )
            db.add(db_emb)
            await db.commit()
            
            # Register in Vector DB Index
            vstore = self.ai_registry.get_vector_store()
            vstore.add_vectors([db_candidate.id], [vector])
            
            # Save vector store to local disk index
            index_path = os.path.join(settings.INDEX_DIR, "candidates.idx")
            vstore.save(index_path)
            
            logger.info(f"Registered Candidate ID {db_candidate.id} in FAISS Index successfully")
        except Exception as e:
            logger.error(f"Failed to index candidate vector: {e}")
            
        return db_candidate
