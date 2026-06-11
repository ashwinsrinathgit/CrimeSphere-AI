# CrimeSphere AI Backend

FastAPI backend for the CrimeSphere AI frontend at `C:\Users\Ashwin\Downloads\huma-vision-core-main\crimesphere-ai`.

## Stack

- FastAPI
- SQLAlchemy + Alembic
- PostgreSQL-ready schema
- Neo4j graph seed generation
- Chroma-style vector search repository with frontend-ready RAG responses
- JWT authentication with role-aware access checks

## Run locally

```powershell
cd C:\Users\Ashwin\Downloads\huma-vision-core-main\crimesphere-ai\backend
py -3 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
py -3 -m app.main
```

API docs:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI: `http://127.0.0.1:8000/openapi.json`

## Mock Users

- `admin@crimesphere.ai` / `CrimeSphere#Admin2026!`
- `investigator@crimesphere.ai` / `CrimeSphere#Investigator2026!`
- `analyst@crimesphere.ai` / `CrimeSphere#Analyst2026!`
- `supervisor@crimesphere.ai` / `CrimeSphere#Supervisor2026!`

## Seed Artifacts

Generate summary metadata and Neo4j Cypher:

```powershell
cd C:\Users\Ashwin\Downloads\huma-vision-core-main\crimesphere-ai\backend
py -3 scripts\export_seed_artifacts.py
```

Output files are written to `backend/generated/`.
