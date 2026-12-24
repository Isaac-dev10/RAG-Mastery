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

## Deliverable

- Vector search benchmark (Week 2 practical outcome) feeding Project 1's benchmark report.

## Reproducibility record

Fill with actuals only (record exact names/versions/commands per AGENTS.md):

| Item | Value |
| --- | --- |
| Embedding model (identifier + version) | _not yet run — planned `all-MiniLM-L6-v2` (Day 2)_ |
| Vector dimensions | _planned 384_ |
| Dataset size | _pending_ |
| Similarity metric | _pending_ |
| Top-K | _pending_ |
| Python version | _pending_ |
| Dependencies | `requirements.txt` / lockfile, _pending_ |
| Evaluation | Precision@K, Recall@K, MRR — _pending_ |

## Results

_To be filled in with measured results only._
