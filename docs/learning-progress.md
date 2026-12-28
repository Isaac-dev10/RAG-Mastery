# Learning Progress

## Current status

- Current week: 2
- Current day: Day 1 model-comparison run completed (2026-12-27); Day 2 exact-vs-approximate in progress — synthetic generation and exact-search timing code done 2026-12-28 (timing instructor-implemented at learner request; learning state still Attempted, see `sessions/week-02/day-02.md` §6); IVF data generation + cell construction verified by instructor re-run 2026-12-28, `approx_top_k` implementation pending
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
- [~] Day 2 — Exact vs approximate NN (evidence: `exact_vs_approx.py` generation + `exact_top_k` + warmup/per-query timing, mean latencies measured 2026-12-28: 0.095 ms at N=1,000, 0.350 ms at 10,000, 6.224 ms at 100,000 — code instructor-implemented at learner request, so learning state remains Attempted; `ivf_prototype.py` clustered generation + cell construction verified by instructor re-run 2026-12-28: 50 cells, 100,000 assigned, largest 2081, smallest 1905. **Partial:** `approx_top_k`, ANN recall benchmark, IVF knowledge check, and learner's own explanations pending)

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
- [~] Distinguish operations, memory, and measured latency — **Attempted** (header wording fixed to operations-per-query during Chunk A refactor; measured latencies recorded 2026-12-28, but the learner has not yet explained the numbers — operations grow 10×/step while latency grew ~3.7× then ~17.8×)
- [~] Measure exact-search latency correctly (warmup excluded, per-query timing) — **Attempted** (code instructor-implemented at learner request 2026-12-28 with warmup + per-query `perf_counter`; learner explanation of results still pending, so not Completed)
- [ ] Distinguish ANN recall@K from relevance Recall@K and explain the IVF miss mechanism — **Not demonstrated** (taught 2026-12-27/28; knowledge-check questions unanswered)
- [~] Explain IVF cells store original document indices and candidate concatenation — **Attempted** (evidence: after a concrete boxes analogy the learner correctly produced the concatenated candidate list for `nearest_cells = [7, 12, 4]`; needed scaffolding and initially said "I don't get you", so not Completed/Mastered)
- [ ] Implement `approx_top_k` and measure ANN recall@10 / latency knee — **Not demonstrated** (cell construction code verified in `ivf_prototype.py`, but `approx_top_k` and the benchmark table not yet implemented)

## Knowledge gaps

- Day 1 written exercises (20 sentences, predictions, keyword traps, own-words note) and knowledge check not yet submitted.
- Week 1 Day 4 acceptance gap: dataset has 10 documents; plan requires ≥500 JSON records.
- Week 1 Day 5 not done: no labeled-query evaluation (Precision@K/Recall@K/MRR), no FastAPI `/search`, no C# HttpClient integration yet.
- Environment note: all Python packages live in repo-root `.venv` (machine `py` has only pip). Run everything with the venv activated; the previous pytest 9.2.0 pass was in `.venv`.
- Week 2 Day 2 unfinished: `approx_top_k` and the ANN recall@10 benchmark table not yet implemented; learner's own explanations of the timing numbers and of why a normalised row has length 1 still pending (timing code was instructor-implemented at learner request — implementation evidence is not learner mastery).
- Week 2 knowledge check unanswered (exact-search scaling, float32 vs float64, timing exclusion, argsort vs argpartition, exact-search guarantee; plus IVF boundary-miss mechanism, `nprobe` effects, ANN vs relevance recall, generous clustered data, `nprobe = 50` degeneration).
- IVF cell-validation output pasted by the learner is still pending (instructor independently re-ran `ivf_prototype.py` 2026-12-28 and verified 50 cells / 100,000 assigned / largest 2081 / smallest 1905).
- Week 2 Day 1 has no separate session checkpoint file yet (evidence is in `experiments/embedding-models/README.md`); own-words explanation of the MiniLM-vs-mpnet findings pending.
- Session-note staleness: `sessions/week-01/day-03.md`–`day-05.md` still say "Not started" and lag the evidence recorded here; preserved as historical records, not rewritten.

## Project status

- Project 1 — Semantic Search Engine (Weeks 1–2): In progress — Week 1 engine works (embeddings, similarity, vectorized retrieval on 10 docs); Week 2 model comparison run done (2026-12-27); exact-search benchmark code complete including measured latencies (`experiments/vector-indexes/exact_vs_approx.py`, instructor-implemented 2026-12-28); IVF clustered generation + cell construction verified (`experiments/vector-indexes/ivf_prototype.py`, instructor re-run 2026-12-28); `approx_top_k`, ANN recall benchmark, labelled set, and benchmark report still pending.
- Project 2 — Custom RAG Engine (Weeks 3–4): Not started.
- Project 3 — Advanced RAG Platform (Weeks 5–10): Not started.
- Project 4 — Production RAG Service (Weeks 11–13): Not started.
- Project 5 — Real-Time Log Intelligence Platform (Weeks 14–15): Not started.
- Project 6 — Enterprise Knowledge Platform (Weeks 16–22): Not started.

## Next action

- Week 2, Day 2 IVF step (learner implements first, instructor reviews): first half of `approx_top_k` in `experiments/vector-indexes/ivf_prototype.py` — centroid scores (predict shape `(50,)`), nearest cells, `candidate_indices` concatenation for one query at `nprobe = 3`; then candidate scoring + relative→original index mapping and the `nprobe ∈ {1, 3, 5, 10, 50}` benchmark (ANN recall@10 vs exact, avg candidates, mean ms/query, knee). Also: learner pastes own cell-validation lines, answers the IVF knowledge-check questions, explains the timing numbers, and restates why a normalised row has length 1. See `sessions/week-02/day-02.md` §6.
- Close remaining Week 1 gaps (500-doc dataset, Day 5 metrics) alongside — they become the benchmark's labeled data.

## Weekly evidence log

Record only completed work with evidence (code, tests, measured results) — never planned or assumed results.

| Week | Outcome evidence | Tests / metrics | Gaps found | Ready for next week? |
| --- | --- | --- | --- | --- |
| 1 | `EmbeddingGenerator` (all-MiniLM-L6-v2, 384-dim, normalized); similarity functions; top-K retrieval; vectorized matmul search (`search.py:33`); saved retrieval output `week-01/results` (RAG document top-1 for all 3 demo queries) | 12 parametrized similarity tests passed in `.venv` (pytest 9.2.0, learner run 2026-12-27; agent shell cannot rerun torch due to sandbox temp restriction) | Only 10 documents (acceptance ≥500); Day 5 evaluation/API/C# not done; Day 1 written exercises pending | Proceed to Week 2 with gaps tracked as open items |
| 2 (partial) | Day 1: MiniLM-vs-mpnet comparison run on identical 10 docs/3 queries (`experiments/embedding-models/`). Day 2: normalised float32 synthetic generation, `exact_top_k`, warmup/per-query timing (`experiments/vector-indexes/exact_vs_approx.py`, instructor-implemented at learner request); IVF clustered generation + cell construction (`experiments/vector-indexes/ivf_prototype.py`) | Day 1 rankings recorded 2026-12-27 (both models top-1 RAG doc; scores not comparable across models). Exact-search mean latencies measured 2026-12-28 in `.venv`: 0.095 ms (N=1,000), 0.350 ms (10,000), 6.224 ms (100,000). IVF script re-run 2026-12-28: 50 cells, 100,000 assigned, largest 2081, smallest 1905. No ANN recall results yet | `approx_top_k` + ANN benchmark + knowledge checks pending; learner explanations (timing numbers, norm=1) pending; Week 1 gaps (≥500 docs, Day 5 metrics, Day 1 exercises) still open; Day 1 has no session checkpoint file | Week not complete — continue Week 2 IVF implementation |
