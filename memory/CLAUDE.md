# Memory — read layer (ADP §10.3)

<!-- HARD CAP: 200 lines. This file survives /compact and is re-injected on
     every compaction — every line here is paid for repeatedly. Reference,
     never inline. The architect curates; prune on every retro. -->

## Project (identity — every role reads this on startup)

TaskFlow — a minimal task-tracking service (FastAPI backend under `api/`, React/Vite frontend under `web/`), used as the ADP install-and-run demo target.

## Pointers (keep ≤5 lines each)

- **Active plan:** docs/plans/2026-06-28-bootstrap.md
- **Dispatch:** docs/tasks/current.md (wire mirror: .adp/dispatch.wire)
- **Context budget:** stop at ≤70% utilization (process.md §6)
- **Role prompts:** docs/prompts/ — referenced, not inlined

## Current Dispatch summary (≤5 lines, architect-maintained)

Week-one bootstrap (plan IN PROGRESS). Backend lifecycle CLOSED: T1 (PATCH toggle) +
T2 (DELETE) DONE/archived 2026-07-01, verdict PASS. Remaining = frontend: Designer →
T3 (frontend honesty) then T4 (wire toggle/delete into UI; unblocked, after T3). Dev
lane drained (persistence + CI deferred). Architect inbox empty.

<!-- {{RUNTIME:...}} markers are filled by the architect AT RUNTIME, not at install.
     They are intentionally NOT `<<<...>>>`, so `grep -r '<<<'` only flags the
     install-time placeholders you must fill before first use. -->>

## Standing facts (per-fact detail lives in memory/*.md — write layer)

<!-- One line per fact, linking the write-layer file:
- Baseline test suite is non-deterministic re: dates → memory/test_baseline_drift.md
-->
- PDCA test-run recipe (host has no pytest/docker; use an isolated venv) → memory/check_test_run_recipe.md
