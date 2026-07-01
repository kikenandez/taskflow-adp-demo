# Fact — how to actually run the test suite for a PDCA Check

**Type:** reference
**Written:** 2026-07-01 (architect session, during T1/T2 Check)

The Windows host has **no `pytest` and no `docker` CLI installed**. The documented
local run is `docker compose up`, but the architect can't use that to independently
re-run the suite for a Check. `python -m pytest` on the system Python fails
("No module named pytest").

**Recipe that works** (used to verify T1/T2 → 6 passed):

```bash
VENV="<scratchpad>/venv"
python -m venv "$VENV"
"$VENV/Scripts/python.exe" -m pip install -q -r api/requirements.txt
"$VENV/Scripts/python.exe" -m pytest tests/ -q
```

- `api/requirements.txt` pins fastapi/uvicorn/pydantic/pytest/httpx — a full test env.
- Build the venv under the session scratchpad, not the repo (keeps the tree clean).
- Expect **1 pre-existing warning**: starlette `PendingDeprecationWarning` (multipart
  import) — unrelated to any task; do not treat as a new failure.

**Why it matters:** verify-before-claim / PDCA Check wants an independent test run, not
trust in the Result block. Without this recipe an architect session either skips the
re-run or wastes time rediscovering the missing-interpreter wall.
