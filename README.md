# Commerce AI Orchestrator

Bootstrap iniziale di una piattaforma iBPA per e-commerce con backend Django/DRF, workflow stub in LangGraph, task asincroni Celery e frontend Next.js minimale.

## Stack

- Backend: Django, Django REST Framework, Celery, Redis, PostgreSQL
- Workflow: LangChain, LangGraph
- Frontend: Next.js 16, TypeScript, Tailwind CSS
- Metadata log: MongoDB
- Python: `uv`

## Quickstart

```bash
cp .env.example .env
cd backend
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Frontend:

```bash
cd frontend
pnpm dev
```

## API stub iniziali

- `GET /api/v1/health/`
- `POST /api/v1/workflows/product-ingest/`

## Note

Questo repository contiene solo il setup minimo necessario. Lo sviluppo funzionale verrà svolto in una fase separata.
