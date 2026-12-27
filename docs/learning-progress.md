# Learning Progress

## Current status

- Current week: 2
- Current day: 1 — first Week 2 task assigned (embedding model comparison)
- Completed hours: Week 1 practical milestones completed; hours not tallied

## Completed lessons (Week 1)

- [~] Day 1 — Embedding fundamentals (theory delivered 2026-12-23; written exercises + knowledge check still pending)
- [x] Day 2 — Embedding models and tokenization (evidence: `.venv` with sentence-transformers; `embeddings/model.py` generates 384-dim `all-MiniLM-L6-v2` embeddings with `normalize_embeddings=True`)
- [x] Day 3 — Vector mathematics and similarity (evidence: `embeddings/similarity.py` — dot product, cosine, Euclidean; 12 parametrized test cases passed in `.venv`, pytest 9.2.0, 2026-12-27)
- [~] Day 4 — Semantic search engine (evidence: `retrieval/search.py` top-K retrieval, vectorized to one matmul `np.dot(document_embeddings, query_embedding.T).flatten()`; saved run output in `week-01/results`. **Partial:** dataset is 10 documents, plan acceptance is ≥500; optional FastAPI `/search` not yet done)
- [ ] Day 5 — Evaluation and C# integration (not started; Precision@K / Recall@K / MRR baseline and C# HttpClient call remain open)

## Knowledge progress

Tracked separately from project progress: building something does not prove understanding. States: **Not demonstrated** (default) → **Attempted** → **Completed** (with evidence) → **Mastered** (can explain and apply without copying). Never skip states without evidence.

### Week 1

- [ ] Explain embeddings and vector spaces in own words — **Not demonstrated** (Day 1 written exercises + knowledge check pending, despite practical embedding work below)
- [ ] Explain the limitations of semantic similarity — **Not demonstrated** (Day 1 taught; knowledge check pending)
- [x] Explain tokenization, pooling, and normalization — **Completed** (evidence: working `EmbeddingGenerator` using model tokenization/pooling; learner correctly explained on 2026-12-27 that with normalized embeddings the cosine denominator `‖a‖ × ‖b‖` equals 1)
- [x] Implement cosine similarity, dot product, and Euclidean distance — **Completed** (evidence: `similarity.py` + 12 passing parametrized tests)
- [x] Explain when dot product and cosine produce equivalent rankings — **Completed** (evidence: replaced per-document cosine loop with a single matmul in `search.py:33` and reasoned that normalized embeddings (norm = 1) make dot product equal cosine)
- [ ] Calculate Precision@K, Recall@K, and MRR from labeled results — Not started (Day 5)

## Knowledge gaps

- Day 1 written exercises (20 sentences, predictions, keyword traps, own-words note) and knowledge check not yet submitted.
- Week 1 Day 4 acceptance gap: dataset has 10 documents; plan requires ≥500 JSON records.
- Week 1 Day 5 not done: no labeled-query evaluation (Precision@K/Recall@K/MRR), no FastAPI `/search`, no C# HttpClient integration yet.
- Environment note: all Python packages live in repo-root `.venv` (machine `py` has only pip). Run everything with the venv activated; the previous pytest 9.2.0 pass was in `.venv`.

## Project status

- Project 1 — Semantic Search Engine (Weeks 1–2): In progress — Week 1 engine works (embeddings, similarity, vectorized retrieval on 10 docs); Week 2 benchmark next.
- Project 2 — Custom RAG Engine (Weeks 3–4): Not started.
- Project 3 — Advanced RAG Platform (Weeks 5–10): Not started.
- Project 4 — Production RAG Service (Weeks 11–13): Not started.
- Project 5 — Real-Time Log Intelligence Platform (Weeks 14–15): Not started.
- Project 6 — Enterprise Knowledge Platform (Weeks 16–22): Not started.

## Next action

- Week 2, Day 1, step 1: compare embedding models on the same documents/queries (see `week-02/README.md`). Close remaining Week 1 gaps (500-doc dataset, Day 5 metrics) alongside — they become the benchmark's labeled data.

## Weekly evidence log

Record only completed work with evidence (code, tests, measured results) — never planned or assumed results.

| Week | Outcome evidence | Tests / metrics | Gaps found | Ready for next week? |
| --- | --- | --- | --- | --- |
| 1 | `EmbeddingGenerator` (all-MiniLM-L6-v2, 384-dim, normalized); similarity functions; top-K retrieval; vectorized matmul search (`search.py:33`); saved retrieval output `week-01/results` (RAG document top-1 for all 3 demo queries) | 12 parametrized similarity tests passed in `.venv` (pytest 9.2.0, learner run 2026-12-27; agent shell cannot rerun torch due to sandbox temp restriction) | Only 10 documents (acceptance ≥500); Day 5 evaluation/API/C# not done; Day 1 written exercises pending | Proceed to Week 2 with gaps tracked as open items |
