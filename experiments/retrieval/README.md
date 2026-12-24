# Experiment — Retrieval

Plan mapping: Weeks 5–7 ([`week-05`](../../week-05/README.md), `week-06`,
`week-07`) in [`projects/advanced-rag/`](../../projects/advanced-rag/README.md);
measured properly in Weeks 8–10.

## Question

How much do BM25, hybrid search, RRF, reranking, query rewriting/multi-query,
and parent-child retrieval each improve over dense-only retrieval — and at what latency/cost?

## Method

- Baseline: dense-only retrieval from Project 2, measured on the Week 8 labeled dataset.
- Change one technique at a time; record Precision/Recall/MRR/NDCG (Weeks 8–9).
- Error analysis (Week 10) before adding more techniques.

## Deliverables

- Hybrid search prototype (Week 5), retrieval optimizer (Week 6), advanced RAG pipeline (Week 7).

## Reproducibility record

Fill with actuals only (record exact names/versions/commands per AGENTS.md):

| Item | Value |
| --- | --- |
| Embedding model (identifier + version) / dimensions | _not yet run (Weeks 5–7)_ |
| Dataset size / relevance labels | _pending (Week 8 dataset)_ |
| Similarity metric | _pending_ |
| Top-K (before / after reranking) | _pending_ |
| Python version / dependencies | _pending_ |
| Evaluation | Precision@K, Recall@K, MRR, NDCG — _pending_ |

## Results

_To be filled in with measured results only._
