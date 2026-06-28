---
name: operational-quick-ref
description: Repo architecture, key paths, run/test/deploy commands. DO trigger at session start for any code role. Do NOT trigger for pure planning/review sessions.
---

# Operational quick reference

**Purpose:** the answers every code session otherwise re-derives — what runs where, how to start it, how to test it. Fill the placeholders once at install; keep ≤150 lines.

## Architecture in five lines

FastAPI backend under api/ (routes → TaskRepository → Pydantic models, in-memory store) and a React+Vite frontend under web/src/ that calls the API over HTTP at :8000. docker-compose runs both services. No database or deploy pipeline yet.

## Key paths

| What | Where |
|---|---|
| Backend entrypoint | `api/main.py` (FastAPI app; routers under api/routes/) |
| Frontend entrypoint | `web/src/main.tsx` → `web/src/components/App.tsx` |
| Config / env | `.env` (copy from .env.example); CORS origin configured in api/main.py |
| Migrations | None — in-memory repo (api/db/repository.py); no migrations yet |
| CI definition | None — CI workflow not installed (re-run ADP init with --ci to add .github/workflows/adp-checks.yml) |

## Commands

| Action | Command |
|---|---|
| Run local stack | `docker compose up`  (API → http://localhost:8000, web → http://localhost:5173) |
| Full test suite | `pytest tests/ -q`  (run from repo root) |
| Single test file | `pytest tests/test_tasks.py -q` |
| Lint / typecheck | None configured; frontend typecheck runs via `tsc` as part of `npm run build` |
| Build | `npm run build`  (in web/ — runs `tsc && vite build`) |
| Deploy (gated — see process.md §8) | None yet |

## Gotchas (n≥2 only — anecdotes stay in the process-miss log)

- In-memory store: every task is lost when the API restarts (api/db/repository.py). The frontend API base URL is hardcoded to http://localhost:8000 in web/src/api.ts.
