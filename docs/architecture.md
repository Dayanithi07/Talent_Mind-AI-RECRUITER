# TalentMind AI Recruiter — Architecture Documentation

This document describes the structural components, data flow, and database models of the **TalentMind AI Recruiter** platform.

---

## Component Diagram

```mermaid
graph TD
    subgraph Frontend [Next.js 15 App]
        UI[Recruiter Dashboard]
        Router[Navigation / Pages]
        State[Theme / Client Context]
    end

    subgraph Backend [FastAPI Server]
        API[API Routers]
        Service[Business Logic Services]
        Registry[DI Module Registry]
    end

    subgraph AIPipeline [Multi-Stage AI Engine]
        Parser[Resume Parser Stage 0]
        Embed[Embedder Stage 1]
        FAISS[FAISS Vector Store Stage 1]
        Rerank[Cross-Encoder Rerank Stage 2]
        Scorer[Weighted Scoring Stage 3]
        LLM[LLM Explainer Stage 3]
    end

    subgraph Storage [Persistence Layer]
        PG[(PostgreSQL DB)]
        Disk[(Local File Storage)]
    end

    UI -->|HTTP Requests| API
    API --> Service
    Service --> Registry
    Registry --> Parser
    Registry --> Embed
    Registry --> FAISS
    Registry --> Rerank
    Registry --> Scorer
    Registry --> LLM
    Service -->|ORM Operations| PG
    Parser -->|Write PDF| Disk
```

---

## 3-Stage AI Ranking Pipeline

1. **Stage 1: Semantic Retrieval**
   - Receives the Job Description text.
   - Generates a text embedding vector using `BAAI/bge-small-en-v1.5` (or falls back to `all-MiniLM-L6-v2`).
   - Searches the FAISS index to retrieve the Top 50 candidates sorted by Inner Product cosine similarity.
   
2. **Stage 2: Cross-Encoder Re-ranking**
   - Feeds the search query and textual candidate summaries into the Cross-Encoder model (`ms-marco-MiniLM-L-6-v2`).
   - Calculates a combined logit score representing query-document relevance.
   - Reranks the Top 50 candidates based on this score.
   
3. **Stage 3: Weighted Scoring & Explainability**
   - Applies the configured weights to calculate a final score out of 100 based on:
     - **Skill Match (30%)**: Technical stack overlap.
     - **Experience Match (20%)**: Experience years matching job requirements.
     - **Project Relevance (15%)**: Project description relevance.
     - **Domain Match (10%)**: Synonym matching for target industry.
     - **Career Growth (10%)**: Chronological timeline promotions.
     - **Behavior Signals (10%)**: Average rating of open source activity, continuous learning, and leadership.
     - **Education (5%)**: Education level hierarchy matching.
   - Feeds match details to the explanation generator (LLM / Rule-based) to write strengths, weaknesses, and interview questions.

---

## PostgreSQL Database Schema

```
+-----------------------------------+
|               jobs                |
+-----------------------------------+
| id (PK)                           |
| title (VARCHAR)                   |
| department (VARCHAR)              |
| description (TEXT)                |
| skills (JSON)                     |
| soft_skills (JSON)                |
| tech_stack (JSON)                 |
| responsibilities (JSON)           |
| experience_years (INT)            |
| education (VARCHAR)               |
| domain (VARCHAR)                  |
| location (VARCHAR)                |
| created_at (TIMESTAMP)            |
+-----------------------------------+
                  |
                  | 1:N
                  v
+-----------------------------------+
|          ranking_results          |
+-----------------------------------+
| id (PK)                           |
| job_id (FK jobs.id)               |
| candidate_id (FK candidates.id)   |
| rank (INT)                        |
| overall_score (FLOAT)             |
| semantic_score (FLOAT)            |
| technical_score (FLOAT)           |
| experience_score (FLOAT)          |
| behavior_score (FLOAT)            |
| projects_score (FLOAT)            |
| domain_score (FLOAT)              |
| education_score (FLOAT)           |
| strengths (JSON)                  |
| weaknesses (JSON)                 |
| reasoning (TEXT)                  |
| confidence (FLOAT)                |
| skill_gap_analysis (JSON)         |
| interview_questions (JSON)        |
| resume_improvements (JSON)        |
| created_at (TIMESTAMP)            |
+-----------------------------------+
                  ^
                  | N:1
+-----------------------------------+
|            candidates             |
+-----------------------------------+
| id (PK)                           |
| first_name (VARCHAR)              |
| last_name (VARCHAR)               |
| email (VARCHAR, UNIQUE)           |
| phone (VARCHAR)                   |
| location (VARCHAR)                |
| github_url (VARCHAR)              |
| linkedin_url (VARCHAR)            |
| summary (TEXT)                    |
| overall_experience_years (INT)    |
| education_level (VARCHAR)         |
| top_skills (JSON)                 |
| created_at (TIMESTAMP)            |
+-----------------------------------+
     |              |              |
     | 1:N          | 1:N          | 1:N
     v              v              v
+----------+   +----------+   +------------------+
| resumes  |   |  skills  |   | behavior_signals |
+----------+   +----------+   +------------------+
| id       |   | id       |   | id               |
| cand_id  |   | cand_id  |   | cand_id          |
| path     |   | name     |   | signal_type      |
| name     |   | years    |   | score            |
| size     |   | prof     |   | description      |
| text     |   | category |   | source           |
+----------+   +----------+   +------------------+
     |
     | 1:N
     v
+-----------------------+
|      embeddings       |
+-----------------------+
| id                    |
| resume_id (FK)        |
| job_id (FK)           |
| vector (JSON)         |
| model_name (VARCHAR)  |
+-----------------------+
```
