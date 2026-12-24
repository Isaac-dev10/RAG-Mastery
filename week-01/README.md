# Week 01 — Embedding Fundamentals and a Semantic Search Engine

Detailed plan: `docs/RAG_Engineering_Learning_Plan.md` §7–§8.
Practical outcome: **semantic search engine** (Project 1, Weeks 1–2 —
see [`projects/semantic-search/`](../projects/semantic-search/README.md)).
Time: 20 hours (theory 4, docs/research 2, exercises 5, project 6, testing/evaluation 2, notes/review 1).

## By the end of this week you should be able to explain and implement

- How embedding models transform text into vectors.
- Why semantic similarity differs from keyword overlap.
- Cosine similarity, dot product, and Euclidean distance.
- The effect of vector normalization.
- Basic retrieval evaluation (Precision@K, Recall@K, MRR).
- A Python retrieval service consumed by a C# client.

## Days

| Day | Theme | Lesson note | Deliverable |
| ---: | --- | --- | --- |
| 1 | Embedding fundamentals | [`lessons/day-01-embedding-fundamentals.md`](lessons/day-01-embedding-fundamentals.md) | Concise technical note on embeddings and semantic search |
| 2 | Embedding models and tokenization | [`lessons/day-02-embedding-models-and-tokenization.md`](lessons/day-02-embedding-models-and-tokenization.md) | Reusable Python embedding generator |
| 3 | Vector mathematics and similarity | [`lessons/day-03-vector-mathematics-and-similarity.md`](lessons/day-03-vector-mathematics-and-similarity.md) | Vector similarity library with unit tests |
| 4 | Build the semantic search engine | [`lessons/day-04-semantic-search-engine.md`](lessons/day-04-semantic-search-engine.md) | Working semantic search engine (+ optional `POST /search`) |
| 5 | Evaluation and C# integration | [`lessons/day-05-evaluation-and-csharp-integration.md`](lessons/day-05-evaluation-and-csharp-integration.md) | 20-query evaluation, baseline metrics, C# console client |

Rule (plan §7/§12): do not insert Qdrant, LangChain, or LlamaIndex this
week. NumPy exact search first; frameworks come after the fundamentals
are understood and measured.

## Layout

- `lessons/` — one note per day: study topics, exercises, deliverable (fill in as you learn)
- `exercises/` — your exercise attempts and experiments
- `project/` — the semantic search engine; intended structure is in [`project/README.md`](project/README.md)

## Week 1 acceptance checklist (plan §8)

- [ ] Explain embeddings and vector spaces in your own words.
- [ ] Generate embeddings locally.
- [ ] Explain tokenization, pooling, and normalization.
- [ ] Implement cosine similarity.
- [ ] Implement dot product and Euclidean distance.
- [ ] Write unit tests for similarity functions.
- [ ] Build a top-K semantic search engine.
- [ ] Create a dataset of at least 500 records.
- [ ] Expose a FastAPI search endpoint.
- [ ] Call the endpoint from C#.
- [ ] Create 20 labeled evaluation queries.
- [ ] Calculate Precision@K, Recall@K, and MRR.
- [ ] Document limitations and experiment results.

## Notes

_To be filled in during the week. Record evidence in `docs/learning-progress.md`, not intentions._
