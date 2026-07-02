import os
import shutil
import logging
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from backend.database import get_db
from backend.schemas.candidate import CandidateResponse
from backend.services.resume_service import ResumeService
from backend.config import settings

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/resumes", tags=["Resumes"])
resume_service = ResumeService()

@router.post("/upload", response_model=List[CandidateResponse])
async def upload_resumes(
    files: List[UploadFile] = File(...),
    db: AsyncSession = Depends(get_db)
):
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    saved_candidates = []
    
    for file in files:
        if not file.filename.lower().endswith(".pdf"):
            logger.warning(f"Skipping non-PDF file: {file.filename}")
            continue
            
        file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
        try:
            # Save PDF file locally
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            
            # Get file size
            file_size = os.path.getsize(file_path)
            
            # Process & Save
            candidate = await resume_service.process_and_save_resume(
                db, 
                file_path=file_path, 
                file_name=file.filename, 
                file_size=file_size
            )
            saved_candidates.append(candidate)
        except Exception as e:
            logger.error(f"Error uploading and processing {file.filename}: {e}")
            # Do not fail entire batch if one fails, continue
            
    if not saved_candidates:
        raise HTTPException(
            status_code=400, 
            detail="No valid resumes were processed. Make sure they are text-based PDF files."
        )
        
    return saved_candidates
