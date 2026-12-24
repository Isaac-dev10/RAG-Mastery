# Experiment — Chunking

Plan mapping: Week 3 ([`week-03`](../../week-03/README.md)) document
processing pipeline in [`projects/custom-rag/`](../../projects/custom-rag/README.md);
revisited during Week 10 optimization.

## Question

Which chunking strategy (size, overlap, structure awareness) plus which
metadata gives the best retrieval for each document type?

## Method

- Implement and compare strategies on the same documents (plan §6, Project 2).
- Keep source location in metadata so failures can be traced to specific chunks.
- Measure retrieval before/after each change; note where chunking is *not* the bottleneck.

## Deliverable

- Chunking comparison feeding the Week 3 pipeline and Project 2's reusable RAG engine.

## Reproducibility record

Fill with actuals only (record exact names/versions/commands per AGENTS.md):

| Item | Value |
| --- | --- |
| Documents (types + count) | _not yet run (Week 3)_ |
| Chunk size | _pending_ |
| Chunk overlap | _pending_ |
| Embedding model (identifier + version) / dimensions | _pending_ |
| Similarity metric / Top-K | _pending_ |
| Python version / dependencies | _pending_ |
| Evaluation | _pending_ |

## Results

_To be filled in with measured results only._
