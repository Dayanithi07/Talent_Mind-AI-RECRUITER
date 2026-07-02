import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Dict, Any, Optional
from backend.config import settings
from backend.models.job import Job
from backend.models.resume import Embedding
from backend.schemas.job import JobCreate
from backend.ai.module_registry import get_ai_registry

logger = logging.getLogger(__name__)

class JobService:
    def __init__(self):
        self.ai_registry = get_ai_registry()

    async def get_all_jobs(self, db: AsyncSession) -> List[Job]:
        result = await db.execute(select(Job).order_by(Job.created_at.desc()))
        return result.scalars().all()

    async def get_job_by_id(self, db: AsyncSession, job_id: int) -> Optional[Job]:
        result = await db.execute(select(Job).filter(Job.id == job_id))
        return result.scalars().first()

    async def create_job(self, db: AsyncSession, job_in: JobCreate) -> Job:
        logger.info(f"Creating job: {job_in.title}")
        
        # 1. Instantiate understanding module
        llm = self.ai_registry.get_llm()
        parsed_jd = llm.analyze_job(job_in.description)
        
        # 2. Create Job record
        db_job = Job(
            title=job_in.title,
            department=job_in.department,
            description=job_in.description,
            skills=parsed_jd.get("skills", []),
            soft_skills=parsed_jd.get("soft_skills", []),
            tech_stack=parsed_jd.get("tech_stack", []),
            responsibilities=parsed_jd.get("responsibilities", []),
            experience_years=parsed_jd.get("experience_years", 0),
            education=parsed_jd.get("education", "Bachelor's Degree"),
            domain=parsed_jd.get("domain", "General Technology"),
            location=parsed_jd.get("location", "Remote")
        )
        db.add(db_job)
        await db.commit()
        await db.refresh(db_job)
        
        # 3. Generate embedding for the job
        try:
            embedder = self.ai_registry.get_embedder()
            # Embed the job description text
            vector = embedder.embed_text(job_in.description)
            
            db_emb = Embedding(
                job_id=db_job.id,
                vector=vector,
                model_name=settings.EMBEDDING_MODEL if hasattr(settings, 'EMBEDDING_MODEL') else "default"
            )
            db.add(db_emb)
            await db.commit()
            logger.info(f"Successfully generated embedding for Job ID {db_job.id}")
        except Exception as e:
            logger.error(f"Failed to generate embedding for job {db_job.id}: {e}")
            
        return db_job
