# T2: Delete a task — `DELETE /tasks/{id}` — ARCHIVED

- **Agent:** developer
- **Status:** DONE 2026-07-01
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 2)
- **Priority:** P1
- **Commits:** `f0c67a4` (code + tests), `679010e` (Result block)
- **Architect verdict:** PASS (PDCA Check 2026-07-01) — see below.

## What was asked

Add `DELETE /tasks/{id}` with a repo method and a 404 path, leaving T1's toggle,
`list`/`create`, CORS, and `web/` untouched.

## What landed

- `api/db/repository.py`: added `delete(task_id) -> bool`
  (`self._items.pop(task_id, None) is not None`) — data access stays inside
  `TaskRepository`.
- `api/routes/tasks.py`: added `DELETE /tasks/{task_id}` (`status_code=204`) →
  `repo.delete(...)`, raising `HTTPException(404, "task not found")` when the id
  is absent; returns `None` (no body).
- `tests/test_tasks.py`: `test_delete_task` (204 + empty body + absence from the
  listing) and `test_delete_missing_task_404`.

## Acceptance criteria — all met

- [x] `DELETE` on an existing task → 204; follow-up `GET /tasks` no longer lists it.
- [x] `DELETE /tasks/9999` → 404.
- [x] Tests cover both; suite green.

## Architect verification (PDCA Check)

- Read the landed code — matches spec; `204` returns no body, `test_delete_task`
  asserts `deleted.content == b""`.
- Confirmed both commits on `main`.
- Ran the full suite in an isolated venv: **6 passed, 1 warning** (same
  pre-existing starlette warning). Independent confirmation.

## Follow-ups spawned

- **T4** — wire delete into the UI (delete button). Unblocked by T1+T2; specced
  2026-07-01, assigned to designer, sequenced after T3.

## Key insight

`dict.pop(id, None) is not None` gives the existence check and the removal in one
atomic expression — no separate `in` test, no key-error path.
