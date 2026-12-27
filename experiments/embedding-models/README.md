# Experiment — Embedding Models

Plan mapping: model choice starts Week 1 Day 2 (`all-MiniLM-L6-v2`,
384-dimensional); systematic comparison is Week 2
([`week-02`](../../week-02/README.md)) inside
[`projects/semantic-search/`](../../projects/semantic-search/README.md).

## Question

Which embedding model — and which normalization/index choice — retrieves
best for a given corpus, measured how?

## Method

- Fix one corpus and one relevance-labeled query set first (Week 1 Day 5 baseline).
- Vary one factor at a time: model, then exact vs approximate index.
- Record model name/version, vector dimensions, normalization, and library versions.
- Measure with Precision@K / Recall@K / MRR (Week 1), extended in Weeks 8–10;
  never report assumed scores.

## Week 2 Day 1 run (2026-12-27): MiniLM vs mpnet, same data

- Script: [`compare_models.py`](compare_models.py) — embeds the same
  `week-01/project/data/documents.json` (10 documents) and 3 fixed queries
  with each model, top-3 by normalized dot product (= cosine).
- Models: `sentence-transformers/all-MiniLM-L6-v2` (384-dim, baseline, already
  run in Week 1) vs `sentence-transformers/all-mpnet-base-v2` (768-dim).
- Run (in repo-root `.venv`):
  `python experiments/embedding-models/compare_models.py`
- Status: **run completed 2026-12-27** in the learner's `.venv` terminal
  (agent sandbox cannot execute torch — writable temp/cache denied there).
  Raw output saved to [`results-day1.txt`](results-day1.txt).
- Baseline already measured (MiniLM, from `week-01/results`): top-1 is the
  RAG document for all 3 queries (0.2649 / 0.5561 / 0.2731); anomaly: OAuth
  ranks #2 for "What is RAG?" (0.1905). mpnet run answers whether that
  anomaly is model-specific or small-dataset noise.

## Deliverable

- Vector search benchmark (Week 2 practical outcome) feeding Project 1's benchmark report.

## Reproducibility record

Fill with actuals only (record exact names/versions/commands per AGENTS.md):

| Item | Value |
| --- | --- |
| Embedding models (identifier) | `sentence-transformers/all-MiniLM-L6-v2`, `sentence-transformers/all-mpnet-base-v2` |
| Vector dimensions | 384 (MiniLM), 768 (mpnet) |
| Dataset size | 10 documents (`week-01/project/data/documents.json`) |
| Queries | 3 fixed demo queries in `compare_models.py` |
| Similarity metric | Cosine via normalized dot product (`normalize_embeddings=True`, one matmul) |
| Top-K | 3 |
| Python version | 3.12.10 (`.venv` at repo root) |
| Dependencies | numpy 2.5.5, sentence-transformers 6.3.0, torch 2.16.0, transformers 5.27.1, pytest 9.2.0 |
| Evaluation | Top-3 rankings compared by eye for Day 1; Precision@K / Recall@K / MRR — pending labeled set (Week 1 Day 5) |

## Results

Measured 2026-12-27 (`.venv`, 10 documents, 3 queries, top-3; norms = 1.000000
for both models, confirming normalized dot product = cosine):

| Query | MiniLM top-1 (384-d) | mpnet top-1 (768-d) |
| --- | --- | --- |
| What is RAG? | retrieval-augmented generation (0.2649) | retrieval-augmented generation (0.2331) |
| How does retrieval augmented generation work? | retrieval-augmented generation (0.5561) | retrieval-augmented generation (0.5730) |
| What is the relationship between LLMs and external documents? | retrieval-augmented generation (0.2731) | retrieval-augmented generation (0.2642) |

### Findings (Day 1, n=10 — directional only)

- **Top-1 agreement:** both models rank the RAG document first for all 3
  queries. Q2 ("How does retrieval augmented generation work?") has an
  identical top-3 under both models.
- **OAuth anomaly resolved as model-specific noise:** OAuth ranked #2 for
  "What is RAG?" under MiniLM (0.1905) but is absent from mpnet's top-3
  (SQL Server #2, 0.1815). With only 10 documents, ranks below #1 are
  unstable — this is why Week 1 Day 5 labeled evaluation matters.
- **Scores are not comparable across models** (different vector spaces):
  compare rankings, not raw cosine values.
- **Timing is not a conclusion:** MiniLM 1.26s vs mpnet 0.21s for 10 docs
  includes first-run warmup and is a single run at tiny n. No speed claim
  until the Week 2 scaling benchmark (Day 2+).
