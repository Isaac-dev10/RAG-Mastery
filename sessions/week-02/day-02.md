# Week 02 - Day 02: Exact vs. Approximate Nearest-Neighbor Search (Part 1)

Status: **In progress.** Lesson introduced 2026-12-27; generation step completed and re-verified 2026-12-28. Exact-search timing, approximate search implementation, and the knowledge check are still pending. Nothing in this session is marked Mastered.

## 1. Session summary

### Topics discussed

- Week 2 concepts from the canonical plan: embedding models, vector indexes, and exact vs. approximate nearest-neighbor search; practical outcome is a vector search benchmark for Project 1 (Semantic Search Engine).
- Prior Week 2 Day 1 evidence reviewed: `all-MiniLM-L6-v2` (384-dim) vs `all-mpnet-base-v2` (768-dim) on the same 10 documents and 3 queries. Both ranked the RAG document top-1; raw cosine scores are not comparable across different vector spaces; Day 1 timing was inconclusive because of warmup and tiny n (`experiments/embedding-models/README.md`).
- Exact search as a flat/brute-force scan of every vector, following the Week 1 matmul in `week-01/project/retrieval/search.py:33`.
- Scaling cost of exact search: `N × d` operations per query and `N × d × 4` bytes of float32 storage.
- Why approximate indexes exist: IVF-style partitioning and HNSW-style graphs were explained conceptually only; no approximate-search library or implementation was introduced in this part.
- The distinction between ANN recall@K (overlap with the exact top-K) and relevance Recall@K (overlap with human-labelled relevant documents) was taught; the relevance-label version remains Week 1 Day 5 work.
- Top-K selection with full sort vs. `argpartition` + sorting only the candidate subset.
- Correct latency measurement design: exclude generation/setup, run one untimed warmup call, time each query separately.
- Generating synthetic normalised float32 matrices (the completed coding step, see §3–§4).

### Important technical explanations and examples

- Library analogy: exact search reads every book; a vector index is like a catalogue that lets a query check only a promising subset (likened to a SQL index vs. a full table scan / LINQ `OrderByDescending(...).Take(10)` over all rows).
- Illustrative arithmetic (a calculation, not a measurement): 1,000,000 documents × 768 dimensions ≈ 768M operations per query and ≈3.1 GB of float32 vectors.
- Tiny hand example: row `[3, 4]` has length 5; dividing by 5 gives `[0.6, 0.8]`, whose length is 1 — the pattern behind row normalisation.
- Normalisation as scalar multiplication: multiplying a row by `1/L` (L = its length) makes its new length `L × (1/L) = 1`; because the scalar is positive, direction is unchanged, which is why normalised dot product equals cosine similarity.
- Learner's own-words attempt on normalisation was: "made them your self it just multiplies" — the scalar-multiplication intuition is present but the precise `L × (1/L)` statement was supplied/refined by the instructor and still needs to be restated cleanly by the learner.
- `float64` (NumPy default, 8 bytes/value) vs `float32` (real MiniLM embeddings, 4 bytes/value): synthetic data must be cast with `.astype(np.float32)` or memory/latency numbers are not comparable.
- Timing traps explained: include neither matrix generation nor the first (cold) BLAS call in the timed region; do not batch all queries into one matmul and divide (that measures throughput, not per-query latency).

### Code discussed

- Existing Week 1 exact search (`np.dot(document_embeddings, query_embedding.T)` in `retrieval/search.py:33`) as the pattern being benchmarked.
- Instructor mini-example and plain pseudocode for Step 2 generation (seeds, shapes, per-row length division), translated with the learner's help from pseudocode to Python.
- Learner's `experiments/vector-indexes/exact_vs_approx.py` (reviewed twice; see §3).
- Pseudocode (not yet implemented by the learner) for `exact_top_k`: scores = matrix @ query; take top-k via `argpartition`; sort only those candidates by score descending.
- Pseudocode (not yet implemented) for the timing harness: untimed generation, one untimed warmup call, then per-query `perf_counter` timing over the 20 fixed queries.

### Decisions made

- NumPy first; no FAISS or vector-database library in this part of Week 2 (consistent with AGENTS.md and the plan's "Week 1: no Qdrant yet" sequencing).
- Teach exact-search scaling before any approximate implementation — one concept at a time.
- Fair-comparison design: queries generated once (seed 123) and reused for every corpus size; corpus generator re-seeded to 0 for each size so only N changes.
- Dimension 384 chosen to match MiniLM's shape only; no embedding model is used in the synthetic experiment.
- No latency results are recorded until the learner implements and runs the timing step — predictions are not results.
- The rag-instructor agent (`.opencode/agents/rag-instructor.md`) was updated in this conversation to the beginner-friendly instructor text, preserving its frontmatter `mode: primary` and the "Files checked for compatibility" note.

## 2. Learning outcomes

### Demonstrated understanding (with evidence)

- Matrix shape pattern: after one correction (first answer named the N=1,000 shape), the learner correctly predicted `(10000, 384)` and `(100000, 384)` — one row per document, columns fixed at d=384. State: **Completed (with evidence)** for shape prediction in this context; not Mastered (needed a prompt).
- Operations/memory arithmetic for d=384 is written correctly in the file header comments (384,000 / 3,840,000 / 38,400,000 operations per query; ≈1.5 MB / 15 MB / 153 MB at 1,000 / 10,000 / 100,000 rows). State: **Attempted** — the arithmetic is right, but the header still labels these numbers "latency =", so the operations-vs-latency distinction is not yet demonstrated.
- Normalisation intuition: learner said normalising "just multiplies" — the scalar-multiplication idea is present. State: **Attempted** — the precise explanation (multiply by `1/L`, new length `L × (1/L) = 1`, direction unchanged) still needs to be restated by the learner in their own words.

### Implemented independently (with instructor scaffolding reviewed)

- `experiments/vector-indexes/exact_vs_approx.py`: generates 20 fixed normalised queries and normalised float32 corpora for N = 1,000 / 10,000 / 100,000 with seeded RNGs, and prints shape/dtype/row-0 norm per size. State: **Completed (with evidence)** for the generation step — re-run verified 2026-12-28 (see §3). Not Mastered: the learner used an instructor mini-example/pseudocode and needed shape prompts.
- Applied review fixes across two rounds: removed the redundant second normalisation, renamed the corpus generator `query_rng` → `corpus_rng`, removed commented-out debug prints, added dtype/row-0-norm output.
- Earlier (Week 2 Day 1, recorded in `experiments/embedding-models/README.md`): the MiniLM-vs-mpnet comparison run completed on identical data; authorship/scaffolding of that script is not re-adjudicated here.

### Struggled with

- Translating the generation step (seeded RNG, float32 cast, per-row normalisation) into Python — needed pseudocode and translation-table support.
- Initially normalising twice (dividing again by lengths that were already ≈1.0).
- Misleading variable name (`query_rng` reused for the corpus) and labelling operation counts as "latency".
- Shape prediction initially answered for the wrong N.

### Still needs practice

- Restating why a normalised row has length 1, in the learner's own words (scalar `1/L`, positive ⇒ direction unchanged).
- Distinguishing operations, memory, and measured latency before/during the timing step.
- Implementing `exact_top_k` and the warmup + per-query timing harness (assigned, not yet attempted in code).
- Answering the five knowledge-check questions from the re-taught lesson (scaling, float32, timing exclusion, argsort vs argpartition, exact-search guarantee).
- ANN recall@K vs relevance Recall@K, and the IVF miss mechanism — taught, not yet demonstrated or implemented.
- Explaining the Day 1 MiniLM-vs-mpnet findings in their own words.

## 3. Project status

### Files created or modified

- Created (learner): `experiments/vector-indexes/exact_vs_approx.py` — currently 16 lines, **untracked in git** at checkpoint time.
- Modified (instructor, earlier in this conversation): `.opencode/agents/rag-instructor.md` — beginner-friendly instructor text merged; tracked-modified, uncommitted at checkpoint time.
- Created/updated by this checkpoint: this session file and `docs/learning-progress.md`.
- No other project files were changed in this session. Historical records were preserved; stale Week 1 session notes (`sessions/week-01/day-04.md`, `day-05.md` still say "Not started") were **not** rewritten — they are flagged as stale in `docs/learning-progress.md` gaps instead.

### Features implemented

- Synthetic benchmark data generation only: 20 normalised queries (seed 123) and normalised float32 corpora at N = 1,000 / 10,000 / 100,000 (seed 0, reset per size), d = 384.
- No search function, no timing, and no approximate index exist yet in the experiment file (verified: no `exact_top_k`, `perf_counter`, or `argpartition` in the file).

### Tests executed and actual results

- Learner run (2026-12-28, from `experiments/` with venv prompt shown): `py -m vector-indexes.exact_vs_approx` printed the three correct shapes (`(1000, 384)`, `(10000, 384)`, `(100000, 384)`) and nothing else — dtype/norm checks were added afterwards.
- Instructor re-run (2026-12-28, repo root): `.venv\Scripts\python.exe experiments/vector-indexes/exact_vs_approx.py` exited successfully and printed, for each size: shape `(N, 384)`, `dtype: float32`, `row0 norm: 1.000000` (6-decimal display).
- Instructor snippet check (2026-12-28): the same generation pattern for N=1,000 gave `dtype after normalize: float32` and unrounded row-0 norm `0.99999994`.
- No pytest suite exists for `experiments/vector-indexes/` and none was run in this session; no timing was executed, so **no latency numbers exist yet** for this experiment.

### Known issues

- Header comments (lines 1–3) still read "latency = … operations per query" — the values are operation counts; relabel to `operations_per_query` during the timing-step edit.
- Script is top-level (no functions/tests yet); acceptable for this experiment stage, to be refactored when `exact_top_k` is added.
- Repository state at checkpoint: `.opencode/agents/rag-instructor.md` modified and `experiments/vector-indexes/` untracked — nothing committed.

## 4. Reproducibility

### Commands used

- Learner (2026-12-28, venv active, from `experiments/`): `py -m vector-indexes.exact_vs_approx` → three shape lines (see §3).
- Instructor verification (2026-12-28, repo root): `.venv\Scripts\python.exe experiments/vector-indexes/exact_vs_approx.py` → three lines with shape/dtype/row0 norm (see §3).
- Instructor version check (2026-12-28): `.venv\Scripts\python.exe -c "import sys, numpy; ..."` → Python 3.12.10, NumPy 2.5.5.
- Recommended canonical run going forward: from repo root with the venv activated, `python experiments/vector-indexes/exact_vs_approx.py`.

### Dependencies and versions

- This experiment imports only NumPy: **NumPy 2.5.5** on **Python 3.12.10**, repo-root `.venv` (measured 2026-12-28).
- Week 2 Day 1 model comparison (prior session, for context; recorded in `experiments/embedding-models/README.md`): sentence-transformers 6.3.0, torch 2.16.0, transformers 5.27.1, pytest 9.2.0 — not used by the synthetic generation script.

### Model identifiers and configurations

- Day 1 (prior): `sentence-transformers/all-MiniLM-L6-v2` (384-dim) vs `sentence-transformers/all-mpnet-base-v2` (768-dim), `normalize_embeddings=True`, cosine via normalised dot product, top-3.
- This session's synthetic experiment: **no embedding model**; d = 384 chosen to match MiniLM's dimensionality only.

### Dataset and experiment settings

- Day 1 (prior): `week-01/project/data/documents.json` (10 documents), 3 fixed queries, top-3; results in `experiments/embedding-models/results-day1.txt`.
- This session: synthetic `standard_normal` data cast to float32 and row-normalised; queries: 20 × 384, `default_rng(123)`, generated once; corpora: N ∈ {1,000, 10,000, 100,000} × 384, `default_rng(0)` reset per size; no relevance labels (labelled evaluation remains Week 1 Day 5); no search/timing run yet.

## 5. Next steps

### Unfinished exercises

- Implement `exact_top_k` + warmup/per-query `perf_counter` timing harness in `experiments/vector-indexes/exact_vs_approx.py`; record a prediction first (will latency grow exactly 10× per size?), then the measured table (N, operations, memory MB, mean ms/query). Fix the header "latency =" wording in the same edit.
- Restate in their own words why a normalised row has length 1.
- Answer the five knowledge-check questions from the re-taught exact-search lesson.
- Then Challenge 2 (only after the timing code is reviewed): IVF-style partition from scratch on clustered synthetic data, `nprobe ∈ {1, 3, 5, 10}`, ANN recall@10 vs exact.
- Carried-over Week 1 gaps: Day 1 written exercises/knowledge check; ≥500-document dataset; Day 5 labelled evaluation (Precision@K/Recall@K/MRR), FastAPI `/search`, C# client.

### Topics to review

- Operations vs memory vs latency (before interpreting timing results).
- ANN recall@K vs relevance Recall@K.
- Explaining the Day 1 MiniLM-vs-mpnet findings in their own words (cross-model scores not comparable).

### Recommended next lesson

Finish this exact-search timing micro-step (learner implements, instructor reviews prediction-vs-measurement), then proceed to the IVF-style approximate-search prototype as the second practical challenge. Do not advance to vector-database libraries until the NumPy prototype is reviewed.
