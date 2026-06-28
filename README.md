# TaskFlow

A small task-tracking service used as the **ADP install-and-run demo target**.

Two clear lanes — a Python/FastAPI backend (`api/`) and a React/Vite frontend
(`web/`) — so that once the Agentic Development Protocol is installed you can show:

- **File-ownership lanes**: developer owns `api/`, designer owns `web/`. Parallel
  agent sessions never collide.
- **Commit hygiene**: exact-path staging enforced by a hook (`git add -A` is denied).
- **A single Dispatch block** that tells each session what to pick up next.

## Stack
- Backend: Python 3.12 + FastAPI + (in-memory repo, swappable for Postgres)
- Frontend: React 18 + TypeScript + Vite
- Run locally: `docker compose up`
- Tests: `pytest tests/ -q`

## Status
Greenfield skeleton. `GET /tasks` and `POST /tasks` work against an in-memory
repository. The frontend lists tasks from the API. This is intentionally small —
the point is to install ADP on top of it during the talk.

---
_Drive-synced source copy (no `.git`). On the other computer, copy this folder to
`C:\dev\taskflow` and run `git init`. See `DEMO_SETUP.md` in the parent folder._
