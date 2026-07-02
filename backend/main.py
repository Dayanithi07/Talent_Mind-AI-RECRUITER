import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.config import settings
from backend.database import sync_engine
from backend.models import Base

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI App
app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Next Generation AI Recruitment Intelligence Platform API",
    version="1.0.0"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, lock down to the frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup DB Schema Creation
@app.on_event("startup")
def startup_event():
    logger.info("Initializing database schemas...")
    try:
        Base.metadata.create_all(bind=sync_engine)
        logger.info("Database schemas initialized successfully.")
    except Exception as e:
        logger.error(f"Failed to initialize database schemas: {e}", exc_info=True)

    # Ensure uploads and vector index directory exists
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    os.makedirs(settings.INDEX_DIR, exist_ok=True)

# Mount upload directory for static access if needed
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

# Include Routers
from backend.routers import jobs, resumes, ranking, candidates, analytics, search, chatbot

app.include_router(jobs.router, prefix=settings.API_V1_STR)
app.include_router(resumes.router, prefix=settings.API_V1_STR)
app.include_router(ranking.router, prefix=settings.API_V1_STR)
app.include_router(candidates.router, prefix=settings.API_V1_STR)
app.include_router(analytics.router, prefix=settings.API_V1_STR)
app.include_router(search.router, prefix=settings.API_V1_STR)
app.include_router(chatbot.router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {
        "status": "online",
        "platform": settings.PROJECT_NAME,
        "version": "1.0.0",
        "endpoints": {
            "jobs": f"{settings.API_V1_STR}/jobs",
            "resumes": f"{settings.API_V1_STR}/resumes/upload",
            "ranking": f"{settings.API_V1_STR}/ranking",
            "candidates": f"{settings.API_V1_STR}/candidates",
            "analytics": f"{settings.API_V1_STR}/analytics",
            "search": f"{settings.API_V1_STR}/search",
            "chatbot": f"{settings.API_V1_STR}/chatbot"
        }
    }
