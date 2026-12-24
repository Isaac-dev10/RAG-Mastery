# Day 4 — Build the Semantic Search Engine (4 hours)

Source: `docs/RAG_Engineering_Learning_Plan.md` §7 (Day 4). Do not start
until Day 3's similarity library passes its tests.

## Build (in `week-01/project/`)

A local application that:

1. Loads documents from JSON.
2. Generates document embeddings.
3. Stores vectors locally.
4. Accepts a search query.
5. Generates a query embedding.
6. Calculates similarity scores.
7. Returns the top five results.
8. Displays document metadata and scores.

Dataset: at least 500 records about programming, ASP.NET Core, Next.js,
SQL Server, software architecture, authentication, and AI. Record shape:
`{id, title, content, category, source}` (example in plan §7).

Constraints: NumPy for exact vector search. **No Qdrant, LangChain, or
LlamaIndex yet** — those arrive in Weeks 2 and 4+ after measurement.

Optional stretch: FastAPI `POST /search` with `{query, top_k}` → top-k
results with scores.

## Deliverable

- [ ] A working semantic search engine (structure in [`../project/README.md`](../project/README.md)).

## Status

- [ ] Not started.
