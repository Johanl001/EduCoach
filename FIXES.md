# EduCoach: Fixes and Production Plan

Audit of `Johanl001/EduCoach` at commit `0ac5e07`, dated 30 December 2026.
Put this file in the repository root.

## 1. Verdict

EduCoach is a project skeleton, not yet a working agent. The only model call uses a retired model, the dependency file does not install, and no agent can use any tool. Plan to rebuild on the existing structure rather than patch it.

## 2. Decide before writing code

**Audience: the Gemini API cannot serve users under 18.** The [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms) bar use in any app directed at, or likely to be accessed by, people under 18. The current code is built around grades 1 to 12.

| Option | What it means |
|---|---|
| A. Adults only (default in this plan) | College students and adult learners. Replace `grade_level` with course and level. Add an 18+ declaration and terms of use. |
| B. School students | Choose a model provider whose terms allow minors, and add verifiable parental consent. Get legal advice first. |

A checkbox alone does not make a school-focused product compliant under option A. The product and its content must be aimed at adults.

**Other defaults.** Change them in the grilling step if you disagree.

- SDK: `google-genai`. ADK (`google-adk`) can be added later if real multi-agent orchestration is needed.
- Model: `gemini-3.8-flash`, read from `GEMINI_MODEL`.
- Billing: paid tier for real users. On the unpaid tier, Google may use submitted content to improve its products.
- Stack: FastAPI, Postgres, a small web frontend, Docker.

## 3. Findings

"Run" means reproduced during the audit. "Read" means found by reading the code. No real Gemini call was made, because no API key was available.

### P0: nothing works until these are fixed

| ID | Problem | Where | Fix | Proof |
|---|---|---|---|---|
| F01 | `google-ai-agents` does not exist on PyPI, so `pip install -r requirements.txt` fails and installs nothing | `requirements.txt` | Remove it. The ADK package is `google-adk` | Run |
| F02 | `gemini-2.0-flash` was shut down on 1 June 2026 | all four `agents/*.py` | Configurable model name, default `gemini-3.8-flash` | Vendor docs |
| F03 | `google.generativeai` is no longer supported | all four `agents/*.py` | Move to `google-genai` with one shared client | Run |
| F04 | Saving a profile raises `FileNotFoundError`: `memory/` is not in the repo | `get_student_profile.py` | Replace JSON storage with a database | Run |
| F05 | Tools are imported but never given to the model | `planner_agent.py` | Register tools through function calling | Read |
| F06 | No router, conversation loop or API. `run.py` sends one hard-coded prompt. Tutor, evaluator and scheduler are never used | `run.py` | Add an orchestrator and API | Read |

### P1: wrong results

| ID | Problem | Where | Fix | Proof |
|---|---|---|---|---|
| F07 | "4.0" is marked wrong against "4", and "Paris." against "Paris" | `grade_answer` | Normalise numbers and punctuation; use rubric grading with structured output for free text | Run |
| F08 | Choice " a" is marked wrong against "A". Lowercase correct choice shows "Unknown" as the answer text | `grade_multiple_choice` | Strip and uppercase both; validate against `options` | Run |
| F09 | Negative duration is accepted and the session ends before it starts. Past dates are accepted | `calendar_api.py` | Validate input | Run |
| F10 | Mixing timezone-aware and naive dates raises `TypeError` | `get_student_schedule` | Require aware datetimes, store UTC | Run |
| F11 | `query_curriculum("math", 10)` returns nothing because matching is case-sensitive | `query_curriculum.py` | Normalise the subject | Run |
| F12 | Exams and deadlines are invented sample data. A user would believe them | `get_upcoming_events` | Read the user's own events; return an empty list if none | Read |
| F13 | Curriculum is hard-coded to two subjects. `rag/` is never read | `query_curriculum.py` | Real ingestion and retrieval with cited sources | Read |

### P2: security, reliability and data

| ID | Problem | Fix |
|---|---|---|
| F14 | No authentication. Any `student_id` can read or overwrite a profile | Take the user ID from a verified session, never from a request or the model |
| F15 | `cancel_event` does not check ownership | Scope every query by user ID |
| F16 | Calendar data lives in memory and is lost on restart | Persist in the database |
| F17 | JSON writes are not atomic or locked | Removed by F04 |
| F18 | No timeout, retry or error handling. `result.text` can be empty or raise on a blocked response | One model wrapper with timeout, limited retries and a safe fallback message |
| F19 | No system instructions, safety settings or prompt-injection defence | Per-agent instructions; treat user and document text as data |
| F20 | No rate limit or cost ceiling | Per-user quotas, input size limit, daily spend cap |
| F21 | `genai.configure` sets global state in four places | Removed by F03 |

### P3: engineering hygiene

| ID | Problem | Fix |
|---|---|---|
| F22 | Test scripts have no assertions; failures are printed and swallowed | Replace with `pytest` and a fake model client |
| F23 | Dependencies are unpinned | `pyproject.toml` with a lock file |
| F24 | `test_setup.py` requires files the repo does not contain (`.env`, `memory/student_memory.json`) | Delete it; validate settings at startup |
| F25 | `run.py` checks the key twice and raises on import | One settings module |
| F26 | No CI, Dockerfile, logging or health check | Add all four |
| F27 | `.gitignore` ignores every `lib/` folder, which will hide frontend code | Narrow the rule |
| F28 | README describes features that do not exist | Rewrite after the build; add `.env.example` |

## 4. Instructions for the AI agent

### 4.1 Install the skills (the human does this once)

[Matt Pocock's skills](https://github.com/mattpocock/skills), for Claude Code:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

[gstack](https://github.com/garrytan/gstack) (needs Git and Bun 1.4.2 or newer; macOS or Linux recommended):

```bash
git clone --branch stable --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack
cd ~/.claude/skills/gstack && GSTACK_UPDATE_CHANNEL=stable ./setup
./setup --pack release
```

For other coding agents, follow the install section of each README.

### 4.2 Add to `CLAUDE.md` or `AGENTS.md`

```markdown
## EduCoach rules
- FIXES.md is the source of truth for scope. Refer to findings by ID.
- Work on a branch per ticket. Never commit to main directly.
- Write a failing test before each bug fix.
- Tests must not call the real model. Use a fake client. Keep a small
  opt-in smoke test for the real API.
- Never commit secrets or user data.
- The user ID always comes from the authenticated session.
- Check SDK and model details against current official docs, not memory.
- Do not claim something works without showing the command and its output.
- Ask before deleting data, force-pushing or deploying.
- Stop at each checkpoint and wait for approval.
```

### 4.3 Workflow

Some of these commands only run when the human types them. If you are the agent and cannot invoke one, ask the user to.

| Step | Command | Purpose |
|---|---|---|
| 1 | `/careful` | Guard against destructive commands. Repeat each session |
| 2 | `/setup-matt-pocock-skills` | Set issue tracker (GitHub) and docs location |
| 3 | `/grill-with-docs` | Settle section 2: audience, scope, hosting. Record decisions as ADRs |
| 4 | `/research` | Confirm current `google-genai` usage, model ID, embedding model, API terms |
| 5 | `/to-spec` then `/to-tickets` | Turn this file and the decisions into ordered tickets |
| 6 | `/plan-eng-review` | Stress-test the plan. **Checkpoint: human approval** |
| 7 | `/implement` with `/tdd` | One ticket at a time |
| 8 | `/diagnosing-bugs` | For any failure without an obvious cause |
| 9 | `/code-review` and `/review` | Check each branch before merge |
| 10 | `/gstack-ship` | Run tests and open the pull request |
| 11 | `/setup-deploy`, `/land-and-deploy`, `/canary` | Deploy to staging, then production. **Checkpoint: human approval before production** |
| 12 | `/document-release` | Make the README match the code |

Use `/handoff` when a session gets long.

Starting prompt:

```text
Read FIXES.md and the whole repository. Do not write code yet.
Follow the workflow in section 4.3, starting at step 1. Tell me which
commands I need to type, and stop at every checkpoint.
```

## 5. Ticket order

| Phase | Work | Findings | Done when |
|---|---|---|---|
| 1. Make it run | Dependencies, settings, `google-genai` client, model wrapper, pytest, CI | F01-F03, F18, F21-F25 | Clean clone installs, CI is green, one real smoke call succeeds |
| 2. Correct tools | Grading, scheduling, curriculum fixes; remove fake events | F07-F12 | Every "Run" case above has a passing test |
| 3. Data and identity | Postgres with migrations, sign-in through an established provider, ownership checks | F04, F14-F17 | A test proves user A cannot read or change user B's data |
| 4. Agent | Router, four roles, tool calling, chat history, streaming | F05, F06, F19 | A user can plan, learn, be graded and schedule in one chat |
| 5. Retrieval | Upload, chunk, embed (pgvector), cite | F13 | Answers cite the source; the agent says when it has none |
| 6. Product | Web UI, age declaration, privacy notice, data export and deletion, usage limits | F20, section 2 | A new user can sign up, use it and delete their account |
| 7. Operate | Docker, health check, logs without chat contents, error alerts, backups | F26-F28 | Staging deploy works and a backup has been restored once |

## 6. Release gate

Do not invite real users until all of these are true.

- [ ] Audience decision is recorded and matches the model provider's terms.
- [ ] A clean clone installs and passes all tests.
- [ ] Cross-user access tests pass.
- [ ] A set of at least 30 tutoring and grading examples has been run against the real model and reviewed by a person.
- [ ] Prompt-injection and unsafe-request cases have been tried and reviewed.
- [ ] Spend cap and rate limits are enabled and tested.
- [ ] Privacy notice and account deletion work, checked against India's DPDP Act.
- [ ] Rollback has been tried on staging.
