# Plan: TaskFlow first-week bootstrap

**Created:** 2026-06-28
**Status:** IN PROGRESS
**Branch:** main
**Owner:** architect

---

## Problem

TaskFlow is a freshly-installed ADP skeleton. The core CRUD loop is half-built:
the `done` field exists end-to-end — `api/models.py` (`Task.done`), the repository,
and `web/src/api.ts` (`Task.done`) — but **nothing in the system can set it or show
it**. `TaskRepository` (`api/db/repository.py`) exposes only `list()` and `add()`;
there is no update, delete, or get-by-id. The frontend (`web/src/components/App.tsx`)
lists titles only, has no completion or delete affordance, and `createTask` in
`web/src/api.ts` never checks `res.ok` — a 422 (empty title) would be parsed as a Task.

The first week's leverage is to close the task lifecycle (complete + delete), make the
frontend honest about API failures, and stand up the test/CI baseline — without
violating the four architecture rules (repo-only data access, Pydantic-model
responses, tz-aware UTC timestamps, scoped CORS).

---

## Proposed solution

Four workstreams, ordered by leverage. WS1 is the spine; everything else hangs off it.

- **WS1 — Complete the task lifecycle (backend first, then UI).** Add `PATCH /tasks/{id}`
  to toggle `done` and `DELETE /tasks/{id}`, each with a repo method and a 404 path.
  This is the cleanest ADP cross-lane demo: developer lands the endpoints (`api/`),
  designer wires the checkbox + delete button (`web/`) in a handoff task once the
  endpoints exist.
- **WS2 — Frontend honesty.** `api.ts` must check `res.ok` and surface errors; the UI
  should render `done` state (strikethrough) and an empty-state. The `done`-rendering
  and error-handling pieces are independent of the backend and can start immediately.
- **WS3 — Test + CI baseline.** Extend `tests/test_tasks.py` to cover the new endpoints
  (toggle, delete, 404s). CI is not installed (`adp.answers` CI_PATH=None); decide
  whether to add `.github/workflows/adp-checks.yml` this week.
- **WS4 — Persistence (deferred).** The in-memory store resets on restart. Arch rule #1
  means a Postgres swap touches only `repository.py`; that isolation is the whole point,
  so persistence is a clean later task, not a first-week one.

Rejected for week one: auth, multi-user, a UI framework/token system. The skeleton is a
demo target — keep the surface small.

---

## Implementation steps

| # | Step | Owner | Effort | Status |
|---|---|---|---|---|
| 1 | `PATCH /tasks/{id}` toggle `done` + `repo.set_done()` + 404 path (T1) | developer | S | NEW |
| 2 | `DELETE /tasks/{id}` + `repo.delete()` + 404 path (T2) | developer | S | NEW |
| 3 | `api.ts` error handling + done-strikethrough + empty-state (T3) | designer | S | NEW |
| 4 | Wire checkbox (toggle) + delete button to new endpoints — handoff after T1/T2 | designer | M | PENDING |
| 5 | Tests for toggle/delete/404 in `tests/test_tasks.py` | developer | S | NEW |
| 6 | CI workflow — DEFERRED to backlog (2026-06-28, human decision) | architect | S | DEFERRED |

**Effort scale:** S = ≤1 hour, M = ≤half-day, L = full day, XL = multi-day.

---

## Progress tracker

| # | Step | Status | Date | Commit | Notes |
|---|---|---|---|---|---|
| 1 | PATCH toggle (T1) | DONE | 2026-07-01 | `a564fc3` | archived; verdict PASS |
| 2 | DELETE (T2) | DONE | 2026-07-01 | `f0c67a4` | archived; verdict PASS |
| 3 | Frontend honesty (T3) | NEW | — | — | designer next; independent of backend |
| 4 | Wire UI to endpoints (T4) | NEW | 2026-07-01 | — | specced + unblocked; do after T3 |
| 5 | Endpoint tests | DONE | 2026-07-01 | `a564fc3`,`f0c67a4` | bundled into T1/T2; 6 passed |
| 6 | CI decision | DEFERRED | 2026-06-28 | — | human chose defer; revisit after T1-T3 |

---

## Backlog (deferred from this plan)

- **Persistence (WS4):** swap in-memory `TaskRepository` for Postgres — touches only
  `api/db/repository.py` per arch rule #1. Deferred: not needed for the demo loop.
- **CI workflow (WS3):** `.github/workflows/adp-checks.yml` (pytest + `tsc` build). Deferred 2026-06-28 by human decision; revisit after T1-T3 land.
- **Frontend token system:** centralize inline styles once a second screen exists
  (`adp.answers` DESIGN_TOKENS). Deferred: one screen today.

---

## Acceptance for plan-level DONE

This plan is DONE when:

- [ ] Steps 1-5 are DONE in the tracker and their tasks ARCHIVED
- [ ] A user can create, complete (toggle), and delete a task end-to-end in the UI
- [ ] `api.ts` surfaces API errors instead of mis-parsing them as tasks
- [ ] Tests cover toggle, delete, and both 404 paths; `pytest tests/ -q` green
- [x] CI decision recorded — DEFERRED to backlog (2026-06-28, human decision)
- [ ] No new regressions in the full test suite

---

*Bootstrap plan — first architect session, 2026-06-28.*
