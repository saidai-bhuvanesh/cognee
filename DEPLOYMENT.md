# Deployment Guide

MemoryOS supports two deployment topologies: a **Local Ephemeral Deployment** (for hackathons/testing) and a **Production Cloud Deployment**.

## 1. Local Deployment (Hackathon Mode)

This mode runs entirely on the host machine using SQLite, LanceDB (file-based), and NetworkX (in-memory).

```bash
# Start the FastAPI Backend
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn apps.api.main:app --reload --port 8000

# Start the Next.js Frontend
cd apps/web
npm install
npm run dev
```

## 2. Production Deployment (Dockerized)

For enterprise scalability, the `docker-compose.yml` file is provided to swap the local databases for true concurrent systems.

```bash
# Boot the entire stack
docker-compose up -d
```

### Components Provisioned:
* **api**: The FastAPI Control Plane
* **web**: The Next.js Dashboard
* **db (PostgreSQL)**: Replaces SQLite for high-concurrency relational property storage.
* **qdrant**: Replaces LanceDB for scalable vector similarity search.
* **redis**: Message broker for asynchronous LLM graph extraction tasks.

### Environment Variables
Production deployments require setting the following in your `.env` or CI/CD secrets:
* `LLM_PROVIDER`, `LLM_MODEL`, `LLM_API_KEY`
* `RELATIONAL_DATABASE=postgresql`
* `POSTGRES_URL`
* `VECTOR_DATABASE=qdrant`
* `QDRANT_URL`
