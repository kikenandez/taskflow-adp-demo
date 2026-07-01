# Active Tasks

**All sessions read this file on startup.** The Dispatch block below tells each session what to pick up next. See `docs/prompts/process.md` for the full protocol (§3 task dispatch, §3a Dispatch block, §4a commit hygiene, §5a Gate 0, §9 session lifecycle, §10 archive convention).

---

## Dispatch — architect-maintained (updated 2026-07-01)

### Status snapshot
- **T1 + T2 DONE and archived 2026-07-01.** Backend task lifecycle is closed: `PATCH /tasks/{id}` (toggle `done`) and `DELETE /tasks/{id}` both live on `main` (`a564fc3`, `f0c67a4`), verdict PASS. Architect re-ran the suite in an isolated venv → 6 passed, 1 pre-existing warning.
- Remaining week-one work is all frontend: **T3** (frontend honesty — error handling + read-only done-state + empty-state) then **T4** (wire the new toggle/delete endpoints into the UI). T4 was step-4 PENDING; now unblocked and specced.
- **Developer lane is drained** — no NEW backend task. Steps 1/2/5 (endpoints + tests) are complete; step 5 was bundled into T1/T2. Persistence + CI stay deferred (backlog). A dev session has nothing to pick up this round.
- Architect inbox: empty (no REVIEW/DONE awaiting). Lanes + arch rules unchanged.

### Designer session (next)
- **Pick up:** T3 — frontend honesty: `api.ts` `res.ok` guards + `done` strikethrough + empty-state (independent of backend).
- **After T3:** T4 — wire toggle (checkbox) + delete (button) to the live `PATCH`/`DELETE` endpoints. **Do T3 first** — both edit `api.ts` and `App.tsx`; they are sequential, not parallel.
- **Do not start:** nothing to avoid — both queued tasks are designer-lane.
- **Context budget:** end session at ≤30% remaining.
- **Standing reminders:** Stay in `web/`; do not touch `api/`, `tests/`, `docs/`. Build on T3's error handling in T4 (don't regress the `res.ok` guards). `npm run build` green before DONE. Keep inline styles minimal/consistent (no token system yet).

### Developer session (next)
- **Nothing queued.** Backend lifecycle is closed; persistence and CI are deferred to backlog. If a new backend need arises (or the human lifts a deferral), the architect will dispatch it here. A dev session can stand down this round.
- **Standing reminders (when work resumes):** Gate 0 on every bug. Stage by exact path (`git add api/... tests/...`); `git status --short` before every commit. Arch rules: data access only via `TaskRepository`; routes return Pydantic models; tz-aware UTC timestamps.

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

### T1: Toggle task completion — `PATCH /tasks/{id}` — ARCHIVED
- **Agent:** developer
- **Status:** DONE 2026-07-01 — archived to `archive/2026-07-01-t1-patch-toggle-done.md`
- **Commit:** `a564fc3`
- **Key insight:** `TaskUpdate` as a separate model keeps `title` optional on PATCH while `done` stays required.
- **Architect verdict:** PASS — suite re-run in isolated venv, 6 passed.
- **Follow-ups spawned:** T4 (wire toggle into UI).

---

### T2: Delete a task — `DELETE /tasks/{id}` — ARCHIVED
- **Agent:** developer
- **Status:** DONE 2026-07-01 — archived to `archive/2026-07-01-t2-delete-task.md`
- **Commit:** `f0c67a4`
- **Key insight:** `dict.pop(id, None) is not None` = existence check + removal in one expression.
- **Architect verdict:** PASS — suite re-run in isolated venv, 6 passed.
- **Follow-ups spawned:** T4 (wire delete into UI).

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

### T4: Wire toggle + delete into the UI
- **Agent:** designer
- **Status:** NEW
- **Plan:** docs/plans/2026-06-28-bootstrap.md (step 4)
- **Priority:** P1
- **Created:** 2026-07-01
- **Blocked-by:** do T3 FIRST (both touch `web/src/api.ts` and `web/src/components/App.tsx`; sequential, not parallel). Backend (T1/T2) is landed and verified — endpoints exist.

**Instruction:**
Wire the now-live backend endpoints into the UI. Touches only `web/`.

Backend contract (verified on `main`, do not change it):
- `PATCH /tasks/{id}` body `{ "done": boolean }` → 200 with the updated `Task`; 404 if the id is unknown.
- `DELETE /tasks/{id}` → 204 (empty body); 404 if unknown.

- In `web/src/api.ts`, add two functions mirroring the existing `listTasks`/`createTask` style (same `BASE`, same `res.ok` guard that T3 introduces — build on T3's error handling, do not regress it):
  - `toggleTask(id: number, done: boolean): Promise<Task>` — `PATCH ${BASE}/tasks/${id}` with `{ done }`, JSON `Content-Type`; throw on non-2xx; return the parsed `Task`.
  - `deleteTask(id: number): Promise<void>` — `DELETE ${BASE}/tasks/${id}`; throw on non-2xx; return nothing (204 has no body — do NOT call `res.json()`).
- In `web/src/components/App.tsx`:
  - Add a checkbox per row bound to `t.done`; on change call `toggleTask(t.id, !t.done)` and replace that task in state with the returned `Task` (keep the read-only strikethrough from T3 driven by `t.done`).
  - Add a delete affordance per row; on click call `deleteTask(t.id)` then remove it from state.
  - Wrap both handlers in `try/catch` consistent with T3's `add()` pattern; on error, leave existing state intact (do not optimistically drop/flip before the request resolves, or reconcile from the response).

**What NOT to change:**
- The API base URL / endpoint shape / status codes (developer-owned contract).
- The backend (`api/`, `tests/`). Stay in `web/`.
- Do not add new persisted fields or a token/design system — inline styles consistent with the existing file are fine.

**Acceptance criteria:**
- [ ] Toggling the checkbox flips `done` server-side and the row's strikethrough updates from the response.
- [ ] Delete removes the row and it stays gone after a reload (`GET /tasks` no longer returns it).
- [ ] A failed toggle/delete (e.g. 404) does not corrupt the list — the row is reconciled from server state, not left in a wrong optimistic state.
- [ ] `npm run build` (in `web/`) passes (`tsc && vite build`), zero new type errors.

**Result:**
(Filled by designer when DONE.)

---

## Archive index (last 10 closed tasks — free lookup)

| Task | Title | Done | Commit | Archive file |
|---|---|---|---|---|
| T1 | `PATCH /tasks/{id}` toggle done | 2026-07-01 | `a564fc3` | `archive/2026-07-01-t1-patch-toggle-done.md` |
| T2 | `DELETE /tasks/{id}` | 2026-07-01 | `f0c67a4` | `archive/2026-07-01-t2-delete-task.md` |

---

*End of current.md.*
