import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import List, Dict, Any, Optional
from backend.models.job import Job
from backend.models.candidate import Candidate
from backend.models.resume import Embedding
from backend.models.ranking import RankingResult
from backend.ai.module_registry import get_ai_registry
from backend.ai.explanation_generator import ExplanationGenerator

logger = logging.getLogger(__name__)

class RankingService:
    def __init__(self):
        self.ai_registry = get_ai_registry()
        self.explainer = ExplanationGenerator()

    async def get_ranking_results(self, db: AsyncSession, job_id: int) -> List[RankingResult]:
        # Fetch existing rankings
        result = await db.execute(
            select(RankingResult)
            .filter(RankingResult.job_id == job_id)
            .options(
                selectinload(RankingResult.candidate)
                .selectinload(Candidate.skills),
                selectinload(RankingResult.candidate)
                .selectinload(Candidate.experiences),
                selectinload(RankingResult.candidate)
                .selectinload(Candidate.behavior_signals)
            )
            .order_by(RankingResult.rank.asc())
        )
        return result.scalars().all()

    async def generate_ranking(self, db: AsyncSession, job_id: int) -> List[RankingResult]:
        logger.info(f"Generating ranking for Job ID: {job_id}")
        
        # 1. Fetch the Job Description details
        job_result = await db.execute(select(Job).filter(Job.id == job_id))
        job = job_result.scalars().first()
        if not job:
            raise ValueError(f"Job with ID {job_id} not found")
            
        # 2. Get Job Embedding
        job_emb_result = await db.execute(select(Embedding).filter(Embedding.job_id == job_id))
        job_emb = job_emb_result.scalars().first()
        
        if job_emb:
            job_vector = job_emb.vector
        else:
            # Generate embedding on the fly if missing
            embedder = self.ai_registry.get_embedder()
            job_vector = embedder.embed_text(job.description)
            # Save it
            db_emb = Embedding(job_id=job.id, vector=job_vector, model_name=settings.EMBEDDING_MODEL if hasattr(settings, 'EMBEDDING_MODEL') else "default")
            db.add(db_emb)
            await db.commit()

        # 3. [STAGE 1] Semantic Retrieval — Query FAISS Vector Store for Top 50 candidates
        vstore = self.ai_registry.get_vector_store()
        top_matches = vstore.search(job_vector, top_k=50) # returns list of (candidate_id, score)
        
        if not top_matches:
            # Fallback: if FAISS index is empty, fetch all candidates from PostgreSQL directly
            cand_result = await db.execute(select(Candidate.id))
            all_ids = cand_result.scalars().all()
            top_matches = [(cid, 0.5) for cid in all_ids]
            logger.warning(f"Vector search returned no candidates. Falling back to all {len(top_matches)} SQL candidates.")
            
        candidate_ids = [cid for cid, _ in top_matches]
        
        # Fetch detailed candidate records
        cand_details_result = await db.execute(
            select(Candidate)
            .filter(Candidate.id.in_(candidate_ids))
            .options(
                selectinload(Candidate.skills),
                selectinload(Candidate.experiences),
                selectinload(Candidate.behavior_signals)
            )
        )
        candidates = cand_details_result.scalars().all()
        candidates_map = {c.id: c for c in candidates}

        # 4. Prepare data for Cross-Encoder
        docs_to_rerank = []
        for cid, sem_score in top_matches:
            c = candidates_map.get(cid)
            if c:
                # Build dict representation
                docs_to_rerank.append({
                    "id": c.id,
                    "first_name": c.first_name,
                    "last_name": c.last_name,
                    "summary": c.summary,
                    "overall_experience_years": c.overall_experience_years,
                    "top_skills": c.top_skills,
                    "education_level": c.education_level,
                    "experiences": [{"title": exp.title, "company": exp.company} for exp in c.experiences],
                    "behavior_signals": [{"signal_type": sig.signal_type, "score": sig.score} for sig in c.behavior_signals]
                })

        # 5. [STAGE 2] Cross-Encoder Re-ranking
        reranker = self.ai_registry.get_reranker()
        # Query text for the cross-encoder: Job title + required skills
        query_text = f"Job Title: {job.title}. Requirements: {', '.join(job.skills)}."
        reranked_docs = reranker.rerank(query_text, docs_to_rerank, top_k=50) # returns list of (doc_dict, rerank_score)

        # 6. [STAGE 3] Weighted Scoring Engine & Explainability
        scorer = self.ai_registry.get_scorer()
        llm = self.ai_registry.get_llm()
        job_data = {
            "title": job.title,
            "skills": job.skills,
            "experience_years": job.experience_years,
            "domain": job.domain,
            "education": job.education
        }

        # Clear existing rankings for this job
        await db.execute(
            select(RankingResult).filter(RankingResult.job_id == job_id)
        )
        # We delete existing rankings for clean reload
        from sqlalchemy import delete
        await db.execute(delete(RankingResult).where(RankingResult.job_id == job_id))
        await db.commit()

        final_rankings = []
        for i, (doc, rerank_score) in enumerate(reranked_docs):
            cand_obj = candidates_map[doc["id"]]
            
            # Weighted Score calculation
            score_res = scorer.calculate_score(doc, job_data, rerank_score)
            overall_score = score_res["overall_score"]
            breakdown = score_res["breakdown"]

            # Explanation generation
            explanation = self.explainer.generate_explanation(doc, job_data)
            
            # Generate interview questions (Bonus)
            interview_questions = llm.generate_interview_questions(doc.get("top_skills", []), job.skills)
            
            # Generate resume improvements (Bonus)
            resume_improvements = llm.generate_resume_suggestions(doc, job.skills)

            # Create DB RankingResult record
            db_ranking = RankingResult(
                job_id=job_id,
                candidate_id=doc["id"],
                rank=i + 1,
                overall_score=overall_score,
                semantic_score=breakdown["semantic_similarity"],
                technical_score=breakdown["skill_match"],
                experience_score=breakdown["experience_match"],
                behavior_score=breakdown["behavior_signals"],
                projects_score=breakdown["project_relevance"],
                domain_score=breakdown["domain_match"],
                education_score=breakdown["education"],
                strengths=explanation.get("strengths", []),
                weaknesses=explanation.get("weaknesses", []),
                reasoning=explanation.get("reasoning", "Strong match identified."),
                confidence=explanation.get("confidence", 0.8),
                skill_gap_analysis=explanation.get("skill_gap", {}),
                interview_questions=interview_questions,
                resume_improvements=resume_improvements
            )
            db.add(db_ranking)
            final_rankings.append(db_ranking)

        await db.commit()
        
        # Re-query with eager loads to return clean models
        return await self.get_ranking_results(db, job_id)
