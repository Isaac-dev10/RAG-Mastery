# Technical Decisions

Why particular tools and architectures were selected. Append new
decisions; never rewrite history — supersede an old decision with a new
entry that explains what changed.

Format per decision: context, decision, alternatives considered,
consequences, status.

## TD-001 — Git repository is the source of truth for learning

- **Context:** Learning must survive switching between ChatGPT, OpenCode, or another coding agent; chat history and agent memory are not portable.
- **Decision:** Record progress, sessions, assessments, experiments, and decisions in this repository (`docs/learning-progress.md`, `sessions/`, `docs/assessments/`, `docs/knowledge-base/`, `experiments/`).
- **Consequences:** Any compatible agent can resume from the last checkpoint; outcomes are only recorded with evidence.
- **Status:** Accepted (2026-12-23).

## TD-002 — Python for AI, C# / ASP.NET Core for enterprise integration

- **Context:** Plan §5 responsibility split.
- **Decision:** Python owns embeddings, retrieval, reranking, and evaluation; ASP.NET Core owns identity, authorization, business logic, orchestration, and public APIs. PostgreSQL holds metadata/tenants; Qdrant or pgvector holds vectors; RabbitMQ carries async ingestion jobs.
- **Status:** Accepted as plan architecture; first exercised Week 1 Day 5 (FastAPI + C# client).

## TD-003 — Implement fundamentals before frameworks

- **Context:** Plan §4/§7 learning principle; Week 1 explicitly excludes Qdrant, LangChain, and LlamaIndex.
- **Decision:** NumPy exact search and hand-written similarity first; introduce vector databases (Week 2) and LangChain/LlamaIndex/LangGraph (Week 14) only after the underlying concepts are understood and measured.
- **Status:** Accepted.

## TD-004 — Start embedding model: `sentence-transformers/all-MiniLM-L6-v2`

- **Context:** Plan §7 Day 2 recommends this compact 384-dimensional model for the local Python environment.
- **Decision:** Use it as the Week 1 model.
- **Status:** Planned — not yet run (Week 1 Day 2). Record actual model identifier, version, and dimensions here once executed.

## TD-005 — Free/open-source and local models first

- **Context:** Budget constraint (plan §1) and reproducibility.
- **Decision:** Prefer local/open-source models and tools; introduce paid APIs only when a specific experiment requires them, and ask first.
- **Status:** Accepted.

## TD-006 — NotebookLM wired into OpenCode via `notebooklm-mcp`

- **Context:** Plan §6.2 NotebookLM study workflow: query phase notebooks for source-backed explanations with citations, without replacing repo notes.
- **Decision:** Add a global OpenCode local MCP server `notebooklm` running `npx -y notebooklm-mcp@latest` (PleasePrompto/notebooklm-mcp), in the OpenCode V2 shape (`mcp.servers.notebooklm`, `type: local`, command array) in `%USERPROFILE%\.config\opencode\opencode.json`. Google sign-in is done by the learner via the server's `setup_auth` tool, which opens Chrome once and caches the session in a persistent profile under `%APPDATA%\notebooklm-mcp\chrome_profile\`.
- **Consequences:** Notebooks can be queried from OpenCode with citations after sign-in and notebook registration. The Chrome profile holds session cookies — treat it as a credential: never commit, share, or copy it into the repo. Optional context saving: after authenticating, `npx notebooklm-mcp config set profile minimal` restricts tools to `ask_question`, `list_notebooks`, `select_notebook`, `get_notebook`, `get_health`.
- **Status:** Configured 2026-12-23 (Node v24, Chrome present). `opencode mcp list`: `✓ notebooklm connected`. Agent-invoked `setup_auth` attempted three times (visible browser, 600s timeout on retries) and returned “Authentication failed or was cancelled” each time — **awaiting learner-run sign-in**: in OpenCode's prompt box (not PowerShell, no slash command exists) send `Run the notebooklm setup_auth tool so I can log in to Google.`, complete login in Chrome leaving it open, then re-verify with `get_health`. Not yet authenticated (`authenticated=false` verified 2026-12-24).
- **Notebooks registered (2026-12-24, share URLs kept only in the local MCP library — do not commit them):** `01 — RAG Foundations` (Weeks 1–4, active), `02 — Retrieval and Evaluation` (Weeks 5–10), `03 — Production and Security` (Weeks 11–13), `04 — Agents and Enterprise` (Weeks 14–20). Total verified via `list_notebooks`: 4.
