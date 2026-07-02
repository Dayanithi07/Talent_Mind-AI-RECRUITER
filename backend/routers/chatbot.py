from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from pydantic import BaseModel
from typing import Optional, List
from backend.database import get_db
from backend.models.candidate import Candidate
from backend.models.job import Job
from backend.ai.module_registry import get_ai_registry
from backend.config import settings
import httpx
import logging

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/chatbot", tags=["Chatbot"])

class ChatRequest(BaseModel):
    message: str
    candidate_id: Optional[int] = None
    job_id: Optional[int] = None
    chat_history: Optional[List[dict]] = [] # list of {"role": str, "content": str}

class ChatResponse(BaseModel):
    reply: str

@router.post("", response_model=ChatResponse)
async def chat_helper(
    req: ChatRequest,
    db: AsyncSession = Depends(get_db)
):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 1. Fetch Candidate context if provided
    cand_info = ""
    candidate = None
    if req.candidate_id:
        cand_res = await db.execute(
            select(Candidate)
            .filter(Candidate.id == req.candidate_id)
            .options(selectinload(Candidate.skills), selectinload(Candidate.experiences))
        )
        candidate = cand_res.scalars().first()
        if candidate:
            skills_str = ", ".join(s.name for s in candidate.skills)
            exp_str = "; ".join(f"{e.title} at {e.company} ({e.start_date}-{e.end_date})" for e in candidate.experiences)
            cand_info = (
                f"Candidate name: {candidate.first_name} {candidate.last_name}. "
                f"Email: {candidate.email}. "
                f"Overall experience: {candidate.overall_experience_years} years. "
                f"Top Skills: {skills_str}. "
                f"Experience list: {exp_str}."
            )

    # 2. Fetch Job context if provided
    job_info = ""
    job = None
    if req.job_id:
        job_res = await db.execute(select(Job).filter(Job.id == req.job_id))
        job = job_res.scalars().first()
        if job:
            job_info = f"Job title: {job.title}. Requirements: {', '.join(job.skills)}. Location: {job.location}."

    # 3. Call LLM provider or rule-based fallback
    reply = ""
    registry = get_ai_registry()
    llm_provider = settings.LLM_PROVIDER
    
    # If API keys are set and provider is openai/groq, call LLM
    if llm_provider == "openai" and settings.OPENAI_API_KEY:
        reply = await _call_openai_chat(req.message, cand_info, job_info, req.chat_history)
    elif llm_provider == "groq" and settings.GROQ_API_KEY:
        reply = await _call_groq_chat(req.message, cand_info, job_info, req.chat_history)
        
    # If no LLM reply, execute rule-based smart chatbot
    if not reply:
        reply = _rule_based_chat(req.message, candidate, job)

    return ChatResponse(reply=reply)

async def _call_openai_chat(message: str, cand_info: str, job_info: str, history: list) -> str:
    try:
        headers = {"Authorization": f"Bearer {settings.OPENAI_API_KEY}"}
        system_content = (
            "You are TalentMind Recruiter Bot, a recruitment analyst. "
            "Help recruiters answer questions about candidates and jobs. Use candidate context if provided.\n"
            f"Candidate Context: {cand_info}\n"
            f"Job Context: {job_info}"
        )
        
        messages = [{"role": "system", "content": system_content}]
        # Add history
        for h in history[-5:]: # keep last 5
            messages.append({"role": h["role"], "content": h["content"]})
        messages.append({"role": "user", "content": message})
        
        payload = {
            "model": "gpt-4o-mini",
            "messages": messages,
            "temperature": 0.7
        }
        async with httpx.AsyncClient() as client:
            r = await client.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=10.0)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        logger.error(f"OpenAI chat helper failed: {e}")
    return ""

async def _call_groq_chat(message: str, cand_info: str, job_info: str, history: list) -> str:
    try:
        headers = {"Authorization": f"Bearer {settings.GROQ_API_KEY}"}
        system_content = (
            "You are TalentMind Recruiter Bot. Help analyze candidate fit.\n"
            f"Candidate Context: {cand_info}\n"
            f"Job Context: {job_info}"
        )
        messages = [{"role": "system", "content": system_content}]
        for h in history[-5:]:
            messages.append({"role": h["role"], "content": h["content"]})
        messages.append({"role": "user", "content": message})
        
        payload = {
            "model": "llama-3.1-8b-instant",
            "messages": messages,
            "temperature": 0.7
        }
        async with httpx.AsyncClient() as client:
            r = await client.post("https://api.groq.com/openai/v1/chat/completions", json=payload, headers=headers, timeout=10.0)
            if r.status_code == 200:
                return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        logger.error(f"Groq chat helper failed: {e}")
    return ""

def _rule_based_chat(message: str, candidate: Optional[Candidate], job: Optional[Job]) -> str:
    msg = message.lower()
    
    if not candidate:
        if job:
            if "skills" in msg or "require" in msg:
                return f"For the {job.title} role, the required technical stack includes: {', '.join(job.skills)}. Also, they need soft skills like: {', '.join(job.soft_skills or [])}."
            return f"I'm ready to help screen candidates for the {job.title} position! Upload resumes or ask questions about candidates to get started."
        return "Hello! I am your Recruitment Intelligence Assistant. Upload a job description or candidates' resumes, and I'll help you match them semantically, analyze skills gap, and formulate interview questions."

    name = f"{candidate.first_name} {candidate.last_name}"
    
    if "skill" in msg or "know" in msg:
        skills = ", ".join(s.name for s in candidate.skills) if candidate.skills else "No specific skills parsed."
        return f"{name} has proficiency in: {skills}. In the resume, the top skills highlighted are: {', '.join(candidate.top_skills or [])}."
        
    if "experience" in msg or "work" in msg or "company" in msg:
        if candidate.experiences:
            exp_details = []
            for exp in candidate.experiences:
                exp_details.append(f"{exp.title} at {exp.company} ({exp.start_date} - {exp.end_date})")
            return f"{name} has {candidate.overall_experience_years} years of overall experience. Their job history includes:\n" + "\n".join(f"- {d}" for d in exp_details)
        return f"{name} has {candidate.overall_experience_years} years of experience, but no detailed work history was extracted."

    if "contact" in msg or "email" in msg or "phone" in msg:
        return f"You can reach {name} at {candidate.email} or by phone at {candidate.phone}. Their profiles are: GitHub: {candidate.github_url or 'N/A'}, LinkedIn: {candidate.linkedin_url or 'N/A'}."

    if "fit" in msg or "hire" in msg or "match" in msg:
        if job:
            overlap = set(s.name.lower() for s in candidate.skills).intersection(set(s.lower() for s in job.skills))
            missing = set(s.lower() for s in job.skills) - set(s.name.lower() for s in candidate.skills)
            return (
                f"Analyzing fit for {name} against {job.title}:\n"
                f"- **Strengths**: Matches core skills like {', '.join(overlap) if overlap else 'general backend engineering'}.\n"
                f"- **Gaps**: Missing candidate signals for {', '.join(missing) if missing else 'none'}.\n"
                f"Overall, they represent a strong semantic match with {candidate.overall_experience_years} years of experience."
            )
        return f"{name} has a strong profile in {', '.join(candidate.top_skills or [])} with {candidate.overall_experience_years} years of experience. Provide a job ID or title to get a detailed match analysis."

    return (
        f"I can help you review {name}'s resume. Ask me about their:\n"
        f"- **Skills**: 'What skills does {candidate.first_name} have?'\n"
        f"- **Experience**: 'Where did they work?'\n"
        f"- **Fit Analysis**: 'Is {candidate.first_name} a good fit for the role?'\n"
        f"- **Contact Details**: 'What is their email/phone?'"
    )
