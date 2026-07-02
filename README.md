# TalentMind AI Recruiter — Next Generation AI Recruitment Intelligence Platform

TalentMind AI Recruiter is a complete production-quality Proof of Concept for an AI-powered recruitment platform. Unlike basic keyword search tools or simple Applicant Tracking Systems (ATS), TalentMind AI Recruiter uses a **3-Stage AI Pipeline** to match jobs and candidate resumes semantically, rerank matching profiles using a Cross-Encoder, and generate a weighted fit score with explainable AI reasoning.

---

## Key Features

- **LLM-Based Job Understanding**: Extracts required skills, soft skills, responsibilities, and experience requirements directly from job description PDF uploads.
- **Robust Resume Parser**: Automatically extracts chronological work experiences, skills inventory, and contact info from PDF uploads.
- **Stage 1 — Semantic Retrieval**: Embeds queries and candidates using `BAAI/bge-small-en-v1.5` and performs inner-product similarity search using **FAISS**.
- **Stage 2 — Cross-Encoder Re-ranking**: Refines vector search results using `cross-encoder/ms-marco-MiniLM-L-6-v2` for precise relevance.
- **Stage 3 — Weighted Candidate Scoring**: Integrates a 7-factor linear score engine (0-100) combining Skill Match, Experience, Projects, Domain, Progression, Behavior, and Education.
- **Explainable AI Reasoning**: Summarizes candidate fit, key strengths, weaknesses, and skill gaps in plain language.
- **Copilot Extras**: Automatically generates custom technical interview questions and resume optimization suggestions.
- **Interactive Recruiter Chatbot**: Recruiter can talk directly to the AI to query specific features or background details of any candidate.
- **Analytics Dashboard**: Visualizes Hiring Funnel progress, candidate experience distributions, and skill heatmaps.
- **Modular AI Architecture**: Runtime-pluggable modules allowing you to swap LLM providers (Groq/OpenAI/Local) or embedding models by editing `config.py` - no code changes required.

---

## System Architecture

```
                  ┌──────────────────────┐
                  │ Recruiter Dashboard  │
                  └──────────┬───────────┘
                             │
                             ▼
                 Upload Job Description
                             │
                             ▼
                 LLM Job Understanding (Stage 0)
                             │
        Extract Skills, Domain, Experience, Soft Skills
                             │
                             ▼
                 Job Requirement Vector
                             │
        ┌────────────────────┴──────────────────┐
        ▼                                       ▼
 Resume Parsing (Stage 0)                Candidate Metadata
        ▼                                       ▼
 Resume Embeddings (Stage 1)             FAISS Vector Store (Top 50)
        ▼                                       ▼
                              Cross-Encoder Re-ranking (Stage 2)
                                                ▼
                              Weighted Candidate Scorer (Stage 3)
                                                ▼
                              Explainability Engine (Strengths & Gaps)
                                                ▼
                              Ranked Shortlist (Top 10 Candidates)
```

---

## Tech Stack

- **Frontend**: Next.js 15, React, TypeScript, TailwindCSS, Framer Motion, Recharts
- **Backend**: FastAPI (Python 3.10), SQLAlchemy (Async), PostgreSQL, Redis
- **AI Models**: SentenceTransformers (`BAAI/bge-small-en-v1.5`, `all-MiniLM-L6-v2`), FAISS, Cross-Encoder (`ms-marco-MiniLM-L-6-v2`)
- **PDF Extraction**: pdfplumber, PyMuPDF, spaCy

---

## Quick Start (Docker Compose)

The easiest way to run the platform is using Docker Compose. Make sure you have Docker installed.

1. **Spin up the stack**:
   ```bash
   docker-compose up --build
   ```
2. **Seed the database**:
   The database tables will be created automatically on startup. Run the standalone python seeder inside the backend container to populate JDs, candidate resumes, and the FAISS vector index:
   ```bash
   docker-compose exec backend python backend/sample_data/seed_data.py
   ```
3. **Launch the interface**:
   - Frontend: `http://localhost:3000`
   - Backend API documentation: `http://localhost:8000/docs`

---

## Manual Local Setup (Without Docker)

### Backend Setup

1. Navigate to the backend folder and create a virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```
3. Run the database seed script:
   This will initialize a local SQLite/Postgres DB and pre-populate it with 5 Jobs, 10 Candidates, and their generated FAISS vector index.
   ```bash
   python sample_data/seed_data.py
   ```
4. Start the FastAPI development server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend folder:
   ```bash
   cd ../frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the Next.js development server:
   ```bash
   npm run dev
   ```
4. Access the web dashboard at `http://localhost:3000`.

---

## Modular AI Configurations

You can modify active models or swap LLM providers anytime without code restructuring. Edit `backend/config.py` (or set environment variables):

```python
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"   # Primary embedding model (runs on CPU)
EMBEDDING_FALLBACK = "all-MiniLM-L6-v2"       # Auto-selected if primary fails
LLM_PROVIDER = "rule-based"                   # Options: rule-based (no keys), groq, openai
CROSS_ENCODER_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
VECTOR_DB = "faiss"
```
