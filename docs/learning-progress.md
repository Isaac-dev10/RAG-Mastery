# Learning Progress

## Current status

- Current week: 2
- Current day: Day 1 model-comparison run completed (2026-12-27); Day 2 exact-vs-approximate Part 1 in progress — synthetic generation step completed 2026-12-28 (see `sessions/week-02/day-02.md`); timing step assigned, not yet attempted
- Completed hours: Week 1 practical milestones completed; Week 2 hours not tallied

## Completed lessons (Week 1)

- [~] Day 1 — Embedding fundamentals (theory delivered 2026-12-23; written exercises + knowledge check still pending)
- [x] Day 2 — Embedding models and tokenization (evidence: `.venv` with sentence-transformers; `embeddings/model.py` generates 384-dim `all-MiniLM-L6-v2` embeddings with `normalize_embeddings=True`)
- [x] Day 3 — Vector mathematics and similarity (evidence: `embeddings/similarity.py` — dot product, cosine, Euclidean; 12 parametrized test cases passed in `.venv`, pytest 9.2.0, 2026-12-27)
- [~] Day 4 — Semantic search engine (evidence: `retrieval/search.py` top-K retrieval, vectorized to one matmul `np.dot(document_embeddings, query_embedding.T).flatten()`; saved run output in `week-01/results`. **Partial:** dataset is 10 documents, plan acceptance is ≥500; optional FastAPI `/search` not yet done)
- [ ] Day 5 — Evaluation and C# integration (not started; Precision@K / Recall@K / MRR baseline and C# HttpClient call remain open)

## Completed lessons (Week 2)

Records live in `experiments/embedding-models/README.md` (Day 1) and `sessions/week-02/day-02.md` (Day 2).

- [~] Day 1 — Embedding model comparison (evidence: `experiments/embedding-models/compare_models.py` run 2026-12-27 in learner `.venv`; MiniLM 384-d vs mpnet 768-d on same 10 documents/3 queries, both top-1 RAG document; **partial:** no separate Day 1 session checkpoint, own-words explanation + knowledge check pending)
- [~] Day 2 — Exact vs approximate NN, Part 1 (evidence: `experiments/vector-indexes/exact_vs_approx.py` generates normalised float32 synthetic corpora N=1,000/10,000/100,000 at d=384 with 20 fixed queries; instructor re-run 2026-12-28 printed correct shapes, `float32`, row0 norm `1.000000` per size. **Partial:** exact-search timing, IVF prototype, ANN recall, and knowledge check pending)

## Knowledge progress

Tracked separately from project progress: building something does not prove understanding. States: **Not demonstrated** (default) → **Attempted** → **Completed** (with evidence) → **Mastered** (can explain and apply without copying). Never skip states without evidence.

### Week 1

- [ ] Explain embeddings and vector spaces in own words — **Not demonstrated** (Day 1 written exercises + knowledge check pending, despite practical embedding work below)
- [ ] Explain the limitations of semantic similarity — **Not demonstrated** (Day 1 taught; knowledge check pending)
- [x] Explain tokenization, pooling, and normalization — **Completed** (evidence: working `EmbeddingGenerator` using model tokenization/pooling; learner correctly explained on 2026-12-27 that with normalized embeddings the cosine denominator `‖a‖ × ‖b‖` equals 1)
- [x] Implement cosine similarity, dot product, and Euclidean distance — **Completed** (evidence: `similarity.py` + 12 passing parametrized tests)
- [x] Explain when dot product and cosine produce equivalent rankings — **Completed** (evidence: replaced per-document cosine loop with a single matmul in `search.py:33` and reasoned that normalized embeddings (norm = 1) make dot product equal cosine)
- [ ] Calculate Precision@K, Recall@K, and MRR from labeled results — Not started (Day 5)

### Week 2

- [~] Compare embedding models on identical data and compare rankings (not raw scores) — **Attempted** (evidence: Day 1 MiniLM-vs-mpnet run completed 2026-12-27, findings recorded in `experiments/embedding-models/README.md`; learner's own-words explanation not yet demonstrated)
- [x] Predict synthetic matrix shapes (rows = N documents, columns = d) — **Completed** (evidence: learner answered `(10000, 384)` and `(100000, 384)` after one correction, and the generation script prints correct shapes for all three sizes; unassisted/independent use not yet shown, so not Mastered)
- [x] Generate normalised float32 synthetic matrices with a seeded RNG — **Completed** (evidence: `experiments/vector-indexes/exact_vs_approx.py`; instructor re-run 2026-12-28 in `.venv`: shapes correct, dtype `float32`, row0 norm `1.000000` at 6 dp for N=1,000/10,000/100,000; built with instructor pseudocode support, so not Mastered)
- [~] Explain why a normalised row has length 1 — **Attempted** (learner said normalising "just multiplies"; the precise statement — multiply by `1/L`, new length `L × (1/L) = 1`, positive scalar leaves direction unchanged — still needs to be restated by the learner)
- [~] Distinguish operations, memory, and measured latency — **Attempted** (operations/memory arithmetic in the experiment header is correct, but headers still say "latency = … operations"; no timing implemented or measured yet)
- [ ] Measure exact-search latency correctly (warmup excluded, per-query timing) — **Not demonstrated** (pseudocode taught; assigned, not attempted in code)
- [ ] Distinguish ANN recall@K from relevance Recall@K and explain the IVF miss mechanism — **Not demonstrated** (taught 2026-12-27/28; knowledge-check questions unanswered, no implementation)

## Knowledge gaps

- Day 1 written exercises (20 sentences, predictions, keyword traps, own-words note) and knowledge check not yet submitted.
- Week 1 Day 4 acceptance gap: dataset has 10 documents; plan requires ≥500 JSON records.
- Week 1 Day 5 not done: no labeled-query evaluation (Precision@K/Recall@K/MRR), no FastAPI `/search`, no C# HttpClient integration yet.
- Environment note: all Python packages live in repo-root `.venv` (machine `py` has only pip). Run everything with the venv activated; the previous pytest 9.2.0 pass was in `.venv`.
- Week 2 Day 2 unfinished: `exact_top_k` and per-query timing not yet implemented (no latency results exist); header comments still say "latency = … operations" and need relabelling to operations-per-query.
- Week 2 knowledge check unanswered (exact-search scaling, float32 vs float64, timing exclusion, argsort vs argpartition, exact-search guarantee; plus ANN recall vs relevance recall and IVF miss mechanism).
- Week 2 Day 1 has no separate session checkpoint file yet (evidence is in `experiments/embedding-models/README.md`); own-words explanation of the MiniLM-vs-mpnet findings pending.
- Session-note staleness: `sessions/week-01/day-03.md`–`day-05.md` still say "Not started" and lag the evidence recorded here; preserved as historical records, not rewritten.

## Project status

- Project 1 — Semantic Search Engine (Weeks 1–2): In progress — Week 1 engine works (embeddings, similarity, vectorized retrieval on 10 docs); Week 2 model comparison run done (2026-12-27); synthetic exact-search benchmark generation step done (`experiments/vector-indexes/exact_vs_approx.py`, verified 2026-12-28); timing, ANN prototype, labelled set, and benchmark report still pending.
- Project 2 — Custom RAG Engine (Weeks 3–4): Not started.
- Project 3 — Advanced RAG Platform (Weeks 5–10): Not started.
- Project 4 — Production RAG Service (Weeks 11–13): Not started.
- Project 5 — Real-Time Log Intelligence Platform (Weeks 14–15): Not started.
- Project 6 — Enterprise Knowledge Platform (Weeks 16–22): Not started.

## Next action

- Week 2, Day 2 timing step (learner implements first, instructor reviews): add `exact_top_k` (matmul → `argpartition` → sort candidates only) and a warmup + per-query `perf_counter` harness to `experiments/vector-indexes/exact_vs_approx.py`; record a prediction first (will latency grow exactly 10× per size?), fix the header "latency =" wording to operations-per-query, restate why a normalised row has length 1, and answer the five knowledge-check questions. See `sessions/week-02/day-02.md` §5.
- Close remaining Week 1 gaps (500-doc dataset, Day 5 metrics) alongside — they become the benchmark's labeled data. Then Challenge 2: IVF-style prototype with ANN recall@10 vs exact (only after timing code is reviewed).

## Weekly evidence log

Record only completed work with evidence (code, tests, measured results) — never planned or assumed results.

| Week | Outcome evidence | Tests / metrics | Gaps found | Ready for next week? |
| --- | --- | --- | --- | --- |
| 1 | `EmbeddingGenerator` (all-MiniLM-L6-v2, 384-dim, normalized); similarity functions; top-K retrieval; vectorized matmul search (`search.py:33`); saved retrieval output `week-01/results` (RAG document top-1 for all 3 demo queries) | 12 parametrized similarity tests passed in `.venv` (pytest 9.2.0, learner run 2026-12-27; agent shell cannot rerun torch due to sandbox temp restriction) | Only 10 documents (acceptance ≥500); Day 5 evaluation/API/C# not done; Day 1 written exercises pending | Proceed to Week 2 with gaps tracked as open items |
| 2 (partial) | Day 1: MiniLM-vs-mpnet comparison run on identical 10 docs/3 queries (`experiments/embedding-models/`). Day 2 Part 1: normalised float32 synthetic generation at N=1,000/10,000/100,000, d=384 (`experiments/vector-indexes/exact_vs_approx.py`) | Day 1 rankings recorded 2026-12-27 (both models top-1 RAG doc; scores not comparable across models). Day 2 script re-run 2026-12-28 in `.venv` (Python 3.12.10, NumPy 2.5.5): correct shapes, `float32`, row0 norm `1.000000` per size. No timing/ANN results yet | Timing + ANN prototype + knowledge check pending; Week 1 gaps (≥500 docs, Day 5 metrics, Day 1 exercises) still open; Day 1 has no session checkpoint file | Week not complete — continue Week 2 timing step |
