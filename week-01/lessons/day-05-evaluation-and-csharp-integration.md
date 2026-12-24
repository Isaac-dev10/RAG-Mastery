# Day 5 — Evaluation and C# Integration (4 hours)

Source: `docs/RAG_Engineering_Learning_Plan.md` §7 (Day 5). Do not start
until Day 4's search engine works end to end.

## Part A — Retrieval evaluation

- Create 20 test queries; manually identify the relevant document IDs for each.
- Implement Precision@K, Recall@K, and MRR.
  - Precision@K = relevant retrieved documents / K
  - Recall@K = relevant retrieved documents / all relevant documents
- Use the results to establish a **baseline**. Do not invent or assume benchmark scores.

## Part B — C# integration

- Create a .NET console application that calls the Python API
  (`POST http://localhost:8000/search`, body `{query, top_k}`) and prints
  the result. The full snippet is in plan §7; read it after attempting
  your own version.
- Python stays responsible for AI processing; C# owns the client/integration side (plan §5).

## Deliverables

- [ ] Python embedding generator
- [ ] Vector similarity implementation
- [ ] Local semantic search engine
- [ ] FastAPI search endpoint
- [ ] C# console client
- [ ] 20-query evaluation dataset
- [ ] Precision@K, Recall@K, and MRR calculations (measured, recorded)
- [ ] README explaining the architecture, limitations, and experiment results

Then run the Week 1 acceptance checklist in [`../README.md`](../README.md)
and the end-of-lesson assessment (5 conceptual questions, 2 coding
challenges, knowledge gaps, independent task).

## Status

- [ ] Not started.
