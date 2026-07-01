# T1: Toggle task completion — `PATCH /tasks/{id}` — ARCHIVED

- **Agent:** developer
- **Status:** DONE 2026-07-01
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 1)
- **Priority:** P1
- **Commits:** `a564fc3` (code + tests), `9e7bd29` (Result block)
- **Architect verdict:** PASS (PDCA Check 2026-07-01) — see below.

## What was asked

Add the ability to toggle a task's `done` state end-to-end without violating the
four arch rules (repo-only data access, Pydantic-model responses, tz-aware UTC,
scoped CORS).

## What landed

- `api/models.py`: added `class TaskUpdate(BaseModel): done: bool` — deliberately
  distinct from `TaskCreate` so `title` is not required on a PATCH.
- `api/db/repository.py`: added `set_done(task_id, done) -> Task | None` using
  `task.model_copy(update={"done": done})`. Preserves `id`/`title`/`created_at`,
  does not bypass the Pydantic model, returns `None` on unknown id.
- `api/routes/tasks.py`: added `PATCH /tasks/{task_id}` (`response_model=Task`) →
  `repo.set_done(...)`, raising `HTTPException(404, "task not found")` when absent.
  Import widened to `from fastapi import APIRouter, HTTPException`.
- `tests/test_tasks.py`: `test_toggle_task_done` (round-trip + immutable-field
  preservation) and `test_toggle_missing_task_404`.

## Acceptance criteria — all met

- [x] `PATCH {done:true}` → 200 with `done:true`; second call flips back to false.
- [x] `PATCH /tasks/9999` → 404.
- [x] New tests cover both paths.
- [x] Data access stays inside `TaskRepository`; route returns a `Task` model.

## Architect verification (PDCA Check)

- Read the landed code in all four files — matches spec exactly.
- Confirmed both commits are on `main` (`git branch --contains`).
- Ran the full suite in an isolated venv against pinned `api/requirements.txt`:
  **6 passed, 1 warning** (pre-existing starlette `PendingDeprecationWarning`,
  unrelated to this change). Independent confirmation of the developer's report.

## Follow-ups spawned

- **T4** — wire the toggle into the UI (checkbox). Unblocked by T1+T2; specced
  2026-07-01, assigned to designer, sequenced after T3.

## Key insight

`TaskUpdate` as a separate model (not a reuse of `TaskCreate`) is what keeps
`title` optional on PATCH while `done` stays required — the clean way to express
a partial update in Pydantic v2 without `Optional` gymnastics.
