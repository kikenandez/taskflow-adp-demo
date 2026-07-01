# Active Tasks

**All sessions read this file on startup.** The Dispatch block below tells each session what to pick up next. See `docs/prompts/process.md` for the full protocol (§3 task dispatch, §3a Dispatch block, §4a commit hygiene, §5a Gate 0, §9 session lifecycle, §10 archive convention).

---

## Dispatch — architect-maintained (updated 2026-07-01)

### Status snapshot
- ADP initialized 2026-06-28 (skeleton `acff00d`, bootstrap plan `docs/plans/2026-06-28-bootstrap.md`). Verified 2026-07-01: tree clean, all specs still accurate against source (`set_done`/`delete` absent, `res.ok` unchecked).
- Core gap unchanged: the `done` field is plumbed end-to-end but nothing can set or show it. Week-one focus = close the task lifecycle (complete + delete) and make the frontend honest about API errors.
- T1/T2/T3 dispatched but **not yet picked up** — no dev/design session has run since install. No P0 blockers. Architect inbox: empty (no REVIEW/DONE tasks).
- Lanes ratified 2026-06-28 (process.md §4 finalized). CI deferred to backlog.

### Developer session (next)
- **Pick up:** T1 — `PATCH /tasks/{id}` to toggle `done` (+ repo method, 404 path, tests)
- **After T1:** T2 (`DELETE /tasks/{id}`)
- **Do not start:** T3 (designer lane, `web/`). Step 4 (wire UI) is PENDING — architect specs it after T1+T2 land.
- **Context budget:** end session at ≤30% remaining
- **Standing reminders:** Gate 0 on every bug. Stage by exact path (`git add api/... tests/...`); `git status --short` before every commit. Arch rules: data access only via `TaskRepository`; routes return Pydantic models; tz-aware UTC timestamps.

### Designer session (next)
- **Pick up:** T3 — frontend honesty: `api.ts` error handling + `done` strikethrough + empty-state (independent of backend)
- **After T3:** no pickup pending — the toggle/delete wiring (step 4) needs T1/T2 first; architect will dispatch it.
- **Context budget:** end session at ≤30% remaining
- **Standing reminders:** Preserve load-bearing test selectors. Stay in `web/`; do not touch `api/`. Keep inline styles minimal and consistent (no token system yet).

### Reviewer queue
- (reviewer role not in use yet — delete this section if it stays empty)

### User actions pending (no session needed)
- (none — lanes approved, CI deferred)

---

## Ownership lanes (RATIFIED 2026-06-28 — finalized in process.md §4)

Approved as-is from `adp.answers`. process.md §4 and the role-prompt `OWNED_PATHS`/`DO_NOT_TOUCH` agree with this table.

| Owner | Owns (writable) | Do NOT touch |
|---|---|---|
| **Developer** | `api/`, `tests/`, `scripts/` | `web/`, `docs/`, `memory/` |
| **Designer** | `web/` (src/, index.html, vite.config.ts, package.json) | `api/`, `tests/`, `docs/`, `memory/` |
| **Architect** | `docs/`, `memory/`, top-level architecture docs | code files (`api/`, `web/`, `tests/`) |
| **Reviewer** | Result block of REVIEW tasks only | everything else |

---

## Architecture rules ratified
(One-liner per rule with date + rationale. Seeded from `adp.answers` ARCH_RULES on init; ratified by use.)

- 2026-06-28: All data access goes through `TaskRepository` (`api/db/repository.py`) — swapping to Postgres later touches only that file.
- 2026-06-28: Endpoints return Pydantic models (`api/models.py`), never raw dicts.
- 2026-06-28: Timestamps are timezone-aware UTC via `datetime.now(timezone.utc)`.
- 2026-06-28: The CORS allow-list lives in `api/main.py` — keep it scoped to the known frontend origin (`http://localhost:5173`).

---

## Process misses log
(Format: "MISS YYYY-MM-DD: {what was skipped} → {cost} → {rule that should have caught it}".)

- (none yet)

---

## Active tasks

### T1: Toggle task completion — `PATCH /tasks/{id}`
- **Agent:** developer
- **Status:** DONE
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 1)
- **Priority:** P1
- **Created:** 2026-06-28
- **Completed:** 2026-07-01

**Instruction:**
Add the ability to toggle a task's `done` state.
- In `api/db/repository.py`, add a method `set_done(self, task_id: int, done: bool) -> Task | None`. It looks up `self._items.get(task_id)`; if missing, return `None`. Otherwise replace the stored `Task` with an updated copy (`task.model_copy(update={"done": done})`) — keep `id`, `title`, `created_at` unchanged — store it back in `self._items` and return it. Do NOT mutate in a way that bypasses the Pydantic model.
- In `api/routes/tasks.py`, add `PATCH /tasks/{task_id}` with `response_model=Task`. Accept a body model for the new state — add `class TaskUpdate(BaseModel): done: bool` to `api/models.py` and use it (do NOT reuse `TaskCreate`; title must not be required here). Call `repo.set_done(task_id, payload.done)`; if it returns `None`, raise `HTTPException(status_code=404, detail="task not found")` (add `from fastapi import APIRouter, HTTPException`).

**What NOT to change:**
- `list_tasks` / `create_task` behavior, the CORS config in `api/main.py`, anything under `web/`.
- Do not add `updated_at` or any new persisted field — out of scope.

**Acceptance criteria:**
- [x] `PATCH /tasks/{id}` with `{"done": true}` returns 200 and the task with `done: true`; a second call with `{"done": false}` flips it back.
- [x] `PATCH /tasks/9999` (nonexistent) returns 404.
- [x] New tests in `tests/test_tasks.py` cover both; `pytest tests/ -q` is green with zero new failures.
- [x] Data access stays inside `TaskRepository`; the route returns a `Task` model.

**Result:**
Done in commit `a564fc3` (on `main`). Changes:
- `api/models.py`: added `TaskUpdate(BaseModel){ done: bool }` (distinct from `TaskCreate` so title is not required on PATCH).
- `api/db/repository.py`: added `set_done(task_id, done) -> Task | None` using `task.model_copy(update={"done": done})` — preserves `id`/`title`/`created_at`, does not bypass the Pydantic model; returns `None` on unknown id.
- `api/routes/tasks.py`: added `PATCH /tasks/{task_id}` (`response_model=Task`) → `repo.set_done(...)`, raising `HTTPException(404, "task not found")` when absent.
- `tests/test_tasks.py`: `test_toggle_task_done` (round-trip + immutable-field preservation) and `test_toggle_missing_task_404`.

Verification: `pytest tests/ -q` → 4 passed, 0 new failures (one pre-existing starlette `PendingDeprecationWarning`, unrelated). New tests confirmed failing on `main` before the fix (404 on the toggle). No touches to `list`/`create`, CORS, or `web/`; no new persisted field.

---

### T2: Delete a task — `DELETE /tasks/{id}`
- **Agent:** developer
- **Status:** DONE
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 2)
- **Priority:** P1
- **Created:** 2026-06-28
- **Completed:** 2026-07-01

**Instruction:**
- In `api/db/repository.py`, add `delete(self, task_id: int) -> bool`: pop from `self._items`; return `True` if a task was removed, `False` if the id was absent.
- In `api/routes/tasks.py`, add `DELETE /tasks/{task_id}` with `status_code=204`. Call `repo.delete(task_id)`; if it returns `False`, raise `HTTPException(404, "task not found")`. Return `None` (204 has no body).

**What NOT to change:**
- T1's toggle endpoint, `list`/`create`, CORS, anything under `web/`.

**Acceptance criteria:**
- [x] `DELETE /tasks/{id}` on an existing task returns 204; a follow-up `GET /tasks` no longer lists it.
- [x] `DELETE /tasks/9999` returns 404.
- [x] Tests cover both in `tests/test_tasks.py`; `pytest tests/ -q` green, zero new failures.

**Result:**
Done in commit `f0c67a4` (on `main`). Changes:
- `api/db/repository.py`: added `delete(task_id) -> bool` (`self._items.pop(task_id, None) is not None`) — data access stays inside `TaskRepository`.
- `api/routes/tasks.py`: added `DELETE /tasks/{task_id}` (`status_code=204`) → `repo.delete(...)`, raising `HTTPException(404, "task not found")` when the id is absent; returns `None` (no body).
- `tests/test_tasks.py`: `test_delete_task` (204 + empty body + absence from listing) and `test_delete_missing_task_404`.

Verification: `pytest tests/ -q` → 6 passed, 0 new failures. Both new tests confirmed failing on `main` before the fix (405, route absent). No touches to T1's toggle, `list`/`create`, CORS, or `web/`.

---

### T3: Frontend honesty — error handling, done-state, empty-state
- **Agent:** designer
- **Status:** NEW
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 3)
- **Priority:** P1
- **Created:** 2026-06-28

**Instruction:**
Independent of the backend work (T1/T2) — touches only `web/`.
- In `web/src/api.ts`, both `listTasks` and `createTask` currently call `res.json()` without checking `res.ok`. Make each throw on a non-2xx response (e.g. `if (!res.ok) throw new Error(\`...${res.status}\`)`) before parsing. This stops a 422 (empty title) from being mis-parsed as a `Task`.
- In `web/src/components/App.tsx`: render `done` state visually (e.g. strikethrough `text-decoration` on completed rows) even though it can't be toggled yet — forward-compatible with T1. Add an empty-state message when `tasks.length === 0`. Wrap the `add()` call so a thrown error doesn't leave the input in a broken state (a simple `try/catch` that keeps the typed title is fine).

**What NOT to change:**
- The API base URL / endpoint shape (the backend contract is owned by the developer lane).
- Do not add a toggle/delete affordance yet — that wiring is step 4, dispatched after T1/T2 land. Rendering done-state read-only is in scope; mutating it is not.
- Stay out of `api/`, `tests/`, `docs/`.

**Acceptance criteria:**
- [ ] A failed `GET`/`POST` throws instead of returning a malformed object; the UI does not render a broken "task" row on a 422.
- [ ] Completed tasks render visually distinct from open ones.
- [ ] Empty list shows an empty-state message.
- [ ] `npm run build` (in `web/`) passes (`tsc && vite build`), zero new type errors.

**Result:**
(Filled by designer when DONE.)

---

## Archive index (last 10 closed tasks — free lookup)

- (none yet)

---

*End of current.md.*
