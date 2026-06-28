---
name: design-principles
description: Design tokens, component patterns, and business invariants for UI work. DO trigger for any frontend/designer task. Do NOT trigger for backend-only work.
---

# Design principles

**Purpose:** stable domain knowledge for the designer lane — tokens, component conventions, accessibility floor, brand constraints. Stable means it doesn't churn weekly; per-feature design decisions live in plans, not here.

## Tokens

| Token | Value | Usage |
|---|---|---|
| none defined yet — Add button uses the browser default | | primary actions only |
| none defined yet — no destructive actions in the UI | | destructive actions only |
| none defined — ad-hoc px in inline styles (e.g. gap 8, margin 2rem) | | all margins/paddings from this scale |
| none defined — system-ui default sizes | | no ad-hoc font sizes |

## Component conventions

- Reuse before create: check `web/src/components/` first; a new component needs n≥2 call sites or a written justification in the task Result.
- State handling: Local React useState only; data fetched via web/src/api.ts — no global store and no data-fetching library yet.
- File placement: PascalCase .tsx, one component per file (e.g. components/App.tsx); named exports; shared fetch helpers in web/src/api.ts.

## Accessibility floor (non-negotiable)

- Interactive elements: keyboard-reachable, visible focus state.
- Color contrast ≥ WCAG AA; never color as the only signal.
- Images/icons that convey meaning carry alt/aria labels.

## Business invariants visible in the UI

| # | Invariant | Why |
|---|---|---|
| 1 | The add-task input no-ops on an empty/whitespace title; every rendered row shows its title | title is required server-side (min_length=1), so empty tasks cannot be created — the UI must not appear to accept them |

## Maintenance

Owned by the designer lane; the architect merges changes (process.md §4). Entries follow the n-counter: a one-off design decision is a plan detail, not a principle.
