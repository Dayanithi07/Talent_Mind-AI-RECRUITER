# TalentMind AI Recruiter — REST API Documentation

Base URL: `http://localhost:8000/api/v1`

---

## 1. Jobs Endpoint

### GET `/jobs`
Lists all active job requirements.
- **Response**: List of Job Objects.

### POST `/jobs`
Creates a job description from text paste.
- **Request Body**:
  ```json
  {
    "title": "Senior React Developer",
    "department": "UI Platform",
    "description": "We are seeking a senior react engineer..."
  }
  ```
- **Response**: Job Object with parsed requirements.

### POST `/jobs/upload`
Uploads a job description PDF file.
- **Form Data**:
  - `title`: string
  - `department`: string (optional)
  - `file`: binary (PDF/TXT)
- **Response**: Job Object with parsed requirements.

---

## 2. Resumes Endpoint

### POST `/resumes/upload`
Batch uploads and parses resumes.
- **Request Body**: Multipart form data with a list of PDF files under the key `files`.
- **Response**: List of Candidate Objects registered in the system and embedded in FAISS.

---

## 3. Candidate Ranking Endpoint

### POST `/ranking`
Triggers the multi-stage ranking pipeline for a specific job description.
- **Request Body**:
  ```json
  {
    "job_id": 1
  }
  ```
- **Response**: List of RankingResult Objects sorted by rank.

### GET `/ranking/{job_id}`
Fetches the existing shortlists ranking results for a job.
- **Response**: List of RankingResult Objects. Generates rankings on the fly if not run yet.

---

## 4. Candidate Profiles Endpoint

### GET `/candidates`
Lists all candidate profiles.
- **Response**: List of Candidates.

### GET `/candidates/{id}`
Retrieves a full candidate profile including work history timeline, skills inventory, and behavioral signal logs.
- **Response**: Detailed Candidate Object.

---

## 5. Analytics Endpoint

### GET `/analytics`
Computes statistics for visualization.
- **Response**: Analytics Summary Object including Hiring Funnel counts, Domain counts, Experience counts, and Skill Heatmap demand vs supply arrays.

---

## 6. Semantic Search Endpoint

### POST `/search`
Queries candidate vectors using Natural Language.
- **Request Body**:
  ```json
  {
    "query": "Senior ML Engineer with PyTorch",
    "top_k": 5
  }
  ```
- **Response**: Sorted array of matched candidate details and similarity scores.

---

## 7. Recruiter Chatbot Endpoint

### POST `/chatbot`
Talks to the AI Copilot.
- **Request Body**:
  ```json
  {
    "message": "Does this candidate have experience leading teams?",
    "candidate_id": 1,
    "job_id": 1,
    "chat_history": []
  }
  ```
- **Response**: Conversational text reply.
