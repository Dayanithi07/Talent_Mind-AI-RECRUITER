import os
import shutil
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from backend.database import get_db
from backend.schemas.job import JobCreate, JobResponse
from backend.services.job_service import JobService
from backend.config import settings

router = APIRouter(prefix="/jobs", tags=["Jobs"])
job_service = JobService()

@router.get("", response_model=List[JobResponse])
async def list_jobs(db: AsyncSession = Depends(get_db)):
    return await job_service.get_all_jobs(db)

@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: int, db: AsyncSession = Depends(get_db)):
    job = await job_service.get_job_by_id(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.post("", response_model=JobResponse)
async def create_job(job_in: JobCreate, db: AsyncSession = Depends(get_db)):
    return await job_service.create_job(db, job_in)

@router.post("/upload", response_model=JobResponse)
async def upload_job_file(
    title: str = Form(...),
    department: Optional[str] = Form(None),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    # Ensure uploads folder exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
    
    # Save file locally
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Read text from file (support PDF)
    text_content = ""
    if file.filename.lower().endswith(".pdf"):
        try:
            import pdfplumber
            with pdfplumber.open(file_path) as pdf:
                text_content = "\n".join(page.extract_text() or "" for page in pdf.pages)
        except Exception as e:
            # Fallback to pure file reading
            text_content = f"Failed to extract PDF text: {e}"
    else:
        # Assume text file
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                text_content = f.read()
        except Exception:
            text_content = "Failed to read text file."

    if not text_content.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from the uploaded file")

    job_create = JobCreate(
        title=title,
        department=department,
        description=text_content
    )
    
    return await job_service.create_job(db, job_create)
