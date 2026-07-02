# TalentMind AI Recruiter — Deployment Guide

This document describes how to configure, run, and scale **TalentMind AI Recruiter** in production.

---

## Environmental Configuration

Create a `.env` file in the root workspace folder to override default configurations.

### Key Configurations

| Variable | Default Value | Description |
|---|---|---|
| `JWT_SECRET_KEY` | `super-secret-jwt-key` | Secret key used for JWT signing. |
| `POSTGRES_SERVER` | `localhost` | PostgreSQL host. Set to `db` in Docker compose. |
| `POSTGRES_USER` | `postgres` | PostgreSQL username. |
| `POSTGRES_PASSWORD` | `postgres` | PostgreSQL password. |
| `POSTGRES_DB` | `talentmind` | PostgreSQL database name. |
| `REDIS_HOST` | `localhost` | Redis host. |
| `REDIS_ENABLED` | `false` | Enable cache. |
| `EMBEDDING_MODEL` | `BAAI/bge-small-en-v1.5` | Model used for semantic vectors. |
| `LLM_PROVIDER` | `rule-based` | Active LLM model: `rule-based`, `openai`, `groq`. |
| `OPENAI_API_KEY` | `None` | OpenAI API key for GPT models. |
| `GROQ_API_KEY` | `None` | Groq API Key for Llama-3/Mistral. |

---

## Upgrading to Production Models

The platform is designed with a **Modular AI Architecture** making swaps simple:

### 1. Swapping the Embedding Model
To upgrade from `bge-small-en-v1.5` (~130MB, CPU) to `bge-large-en-v1.5` (~1.34GB, GPU-recommended) or OpenAI embeddings:
1. Update `.env`:
   ```bash
   EMBEDDING_MODEL=BAAI/bge-large-en-v1.5
   ```
2. Re-run database seeding to generate the new vector index.

### 2. Enabling Advanced LLM Explanations & Job Extraction
1. Obtain an API key from OpenAI or Groq.
2. Update `.env`:
   ```bash
   LLM_PROVIDER=openai
   OPENAI_API_KEY=sk-proj-YOUR_KEY
   ```
3. Restart backend. The registry will dynamically fetch this implementation for job parsing and explanation generation.

---

## Production Docker Deployment

For enterprise setups, bind the services behind an Nginx reverse proxy:

```bash
docker-compose -f docker-compose.yml up -d --build
```

Ensure volumes are persisted:
- PostgreSQL data: mapped to `pgdata` volume.
- Uploaded PDF resumes: mapped to `backend-uploads` volume.
- FAISS vector files: mapped to `backend-indices` volume.
