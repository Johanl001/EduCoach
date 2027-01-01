# Bugs and Fixes — EduCoach

Source of truth for findings: `FIXES.md` (audit of commit `0ac5e07`).
Statuses: `FIXED`, `IN PROGRESS`, `PENDING`, `BLOCKED`.

---

## Phase 1 — Make it run (P0: nothing works until fixed)

### F01 — `google-ai-agents` does not exist on PyPI
**Where:** `requirements.txt`
**Fix:** Removed `google-ai-agents`, `google-generativeai`, `google-ai-generativelanguage`. Replaced with `google-genai`. Added `pyproject.toml` with pinned ranges.
**Status:** `FIXED` (commit `c9b701a`)

### F02 — `gemini-2.0-flash` shut down (1 June 2026)
**Where:** `agents/planner_agent.py`, `agents/tutor_agent.py`, `agents/evaluator_agent.py`, `agents/scheduler_agent.py`
**Fix:** Model name now read from `GEMINI_MODEL` env var, default `gemini-3.8-flash`. Set in `config.py`.
**Status:** `FIXED` (commit `290e2b8`)

### F03 — `google.generativeai` no longer supported
**Where:** All four `agents/*.py`
**Fix:** Migrated to `google-genai` SDK with one shared `genai.Client` in `client.py`. Removed four `genai.configure()` calls.
**Status:** `FIXED` (commit `2d7fcc2`, `290e2b8`)

### F18 — No timeout, retry or error handling
**Where:** `agents/*.py`
**Fix:** Added `model.py` with `ModelWrapper` — bounded retries (default 3), exponential backoff, safe fallback message on persistent failure. Accepts injectable client for tests.
**Status:** `FIXED` (commit `404bfe7`)

### F21 — `genai.configure` sets global state in four places
**Where:** All four `agents/*.py`
**Fix:** Removed by F03 — single shared client in `client.py`, no global `configure()` calls.
**Status:** `FIXED` (commit `2d7fcc2`)

### F22 — Test scripts have no assertions; failures printed and swallowed
**Where:** `test_setup.py`
**Fix:** Replaced with `tests/` directory using `pytest`. Fake model client avoids real API calls. 9 tests, all passing.
**Status:** `FIXED` (commit `56625d8`)

### F23 — Dependencies unpinned
**Where:** `requirements.txt`
**Fix:** Added `pyproject.toml` with pinned version ranges (`google-genai>=1.0.0,<2.0.0`, etc.). `requirements.txt` updated accordingly.
**Status:** `FIXED` (commit `c9b701a`)

### F24 — `test_setup.py` requires files repo doesn't contain
**Where:** `test_setup.py`
**Fix:** Deleted `test_setup.py`. Settings validated at startup via `config.py`.
**Status:** `FIXED` (commit `56625d8`)

### F25 — `run.py` checks key twice and raises on import
**Where:** `run.py`
**Fix:** Created `config.py` as single settings module. `run.py` imports `GOOGLE_API_KEY` from `config` for validation at startup. `build_planner_agent()` no longer takes `api_key`.
**Status:** `FIXED` (commit `d2fd597`)

---

## Phase 2 — Correct tools (P1: wrong results)

### F07 — "4.0" marked wrong against "4", "Paris." against "Paris"
**Where:** `grade_answer`
**Fix:** Added `_normalize_text()` that strips, lowercases, strips trailing punctuation, and normalizes whole-number decimals (`4.0` → `4`) before comparison.
**Status:** `FIXED` (commit `6cc9970`)

### F08 — Choice " a" marked wrong against "A"; lowercase correct choice shows "Unknown"
**Where:** `grade_multiple_choice`
**Fix:** Strip and uppercase both choices for comparison; look up correct choice text with the uppercase key via `options.get(normalized_correct, ...)`.
**Status:** `FIXED` (commit `6cc9970`)

### F09 — Negative duration accepted; session ends before it starts; past dates accepted
**Where:** `calendar_api.py`
**Fix:** `schedule_study_session` now raises `ValueError` for non-positive duration and for start times not in the future.
**Status:** `FIXED` (commit `28544f3`)

### F10 — Mixing timezone-aware and naive dates raises `TypeError`
**Where:** `get_student_schedule`
**Fix:** Added `_ensure_aware()` helper that assumes UTC for naive datetimes; applied to start_time, start_date, and end_date before comparison.
**Status:** `FIXED` (commit `28544f3`)

### F11 — `query_curriculum("math", 10)` returns nothing (case-sensitive matching)
**Where:** `query_curriculum.py`
**Fix:** Subject normalized with `strip().title()` before lookup, so `"math"`, `"MATH"`, and `"Math"` all match.
**Status:** `FIXED` (commit `28544f3`)

### F12 — Exams and deadlines are invented sample data
**Where:** `get_upcoming_events`
**Fix:** Now reads real scheduled events from the `CalendarAPI` instance and returns only events within the look-ahead window; returns an empty list when none are scheduled.
**Status:** `FIXED` (commit `28544f3`)

### F13 — Curriculum hard-coded to two subjects; `rag/` never read
**Where:** `query_curriculum.py`
**Fix:** Not yet started
**Status:** `PENDING`

---

## Phase 3 — Data and identity (P2: security, reliability, data)

### F04 — `memory/` not in repo; `FileNotFoundError` on profile save
**Where:** `get_student_profile.py`
**Fix:** Not yet started
**Status:** `PENDING`

### F14 — No authentication; any `student_id` can read/overwrite profile
**Where:** All MCP tools
**Fix:** Not yet started
**Status:** `PENDING`

### F15 — `cancel_event` does not check ownership
**Where:** `calendar_api.py`
**Fix:** Not yet started
**Status:** `PENDING`

### F16 — Calendar data in memory, lost on restart
**Where:** `calendar_api.py`
**Fix:** Not yet started
**Status:** `PENDING`

### F17 — JSON writes not atomic or locked
**Where:** `get_student_profile.py`
**Fix:** Not yet started (superseded by F04 → database)
**Status:** `PENDING`

### F19 — No system instructions, safety settings, prompt-injection defence
**Where:** All agents
**Fix:** Not yet started
**Status:** `PENDING`

### F20 — No rate limit or cost ceiling
**Where:** All agents
**Fix:** Not yet started
**Status:** `PENDING`

---

## Phase 4 — Agent (F05, F06, F19)

### F05 — Tools imported but never given to model
**Where:** `planner_agent.py`
**Fix:** Not yet started
**Status:** `PENDING`

### F06 — No router, conversation loop, or API
**Where:** `run.py`
**Fix:** Not yet started
**Status:** `PENDING`

---

## Phase 5 — Retrieval (F13)

See Phase 2 above.

---

## Phase 6 — Product (F20, audience decision)

See Phase 2 above. Audience decision: adults only (college + adult learners) per FIXES.md section 2.

---

## Phase 7 — Operate (F26-F28)

### F26 — No CI, Dockerfile, logging, health check
**Fix:** Not yet started
**Status:** `PENDING`

### F27 — `.gitignore` ignores every `lib/` folder
**Fix:** Not yet started
**Status:** `PENDING`

### F28 — README describes features that do not exist
**Fix:** Not yet started
**Status:** `PENDING`

---

## Summary

| Phase | Findings | Fixed | Pending |
|-------|----------|-------|---------|
| 1. Make it run | F01-F03, F18, F21-F25 | 9/9 | 0 |
| 2. Correct tools | F07-F12 | 7/7 | 0 |
| 3. Data and identity | F04, F14-F17 | 0/5 | 5 |
| 4. Agent | F05, F06, F19 | 0/3 | 3 |
| 5. Retrieval | F13 | 0/1 | 1 |
| 6. Product | F20 | 0/1 | 1 |
| 7. Operate | F26-F28 | 0/3 | 3 |
| **Total** | **28** | **16** | **12** |
