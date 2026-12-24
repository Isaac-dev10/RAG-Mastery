# Day 2 — Embedding Models and Tokenization (4 hours)

Source: `docs/RAG_Engineering_Learning_Plan.md` §7 (Day 2). Do not start
until Day 1's knowledge check is passed.

## Study

- Tokenization, token IDs, and vocabulary.
- Transformer encoders and attention at a conceptual level.
- Hidden states and pooling.
- Sentence embeddings and normalization.
- Embedding inference and model limitations.

## Setup (from the plan)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install sentence-transformers numpy pandas matplotlib
```

Start model: `sentence-transformers/all-MiniLM-L6-v2` (compact, 384-dimensional embeddings).
Explain each dependency before using it; record the model/version in the project README.

## Exercises

1. Generate embeddings for 100 sentences.
2. Print and inspect vector dimensions.
3. Compare similar and unrelated sentences.
4. Compare normalized and unnormalized vectors.
5. Experiment with changes in sentence wording.

## Deliverable

- [ ] A reusable Python embedding generator (typed, modular — you implement it first; the instructor reviews).

## Status

- [ ] Not started.
