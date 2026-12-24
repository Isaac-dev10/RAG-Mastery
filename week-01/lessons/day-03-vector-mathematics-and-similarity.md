# Day 3 — Vector Mathematics and Similarity (4 hours)

Source: `docs/RAG_Engineering_Learning_Plan.md` §7 (Day 3). Do not start
until Day 2's deliverable is reviewed.

## Study

- **Dot product:** `A · B = sum(a[i] * b[i])`
- **Cosine similarity:** `cos(A, B) = (A · B) / (||A|| * ||B||)`
- **Euclidean distance:** `distance(A, B) = sqrt(sum((a[i] - b[i])^2))`

Prefer a NumPy implementation you write yourself before any specialized
library (see `AGENTS.md` implementation rules).

## Exercises

- Compare all three measures.
- Test identical, orthogonal, and opposite vectors.
- Compare normalized and unnormalized vectors.
- Explain when dot product and cosine similarity produce equivalent rankings.

## Deliverable

- [ ] A small vector similarity library with unit tests (target: `project/embeddings/similarity.py` + `project/tests/`).

## Status

- [ ] Not started.
