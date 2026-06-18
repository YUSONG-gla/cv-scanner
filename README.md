# AI CV Screening System — Python Version

FastAPI + React + PostgreSQL MVP for AI-powered CV management and candidate screening.

## Start

```bash
cd ai-cv-screening-python
docker compose up -d db
```

Backend:

```bash
cd backend
cp .env.example .env
pip install -r requirements.txt
alembic upgrade head
python seed.py
uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open: http://localhost:5173

Demo login:

```text
hr@example.com
password123
```

API docs: http://localhost:8000/docs
