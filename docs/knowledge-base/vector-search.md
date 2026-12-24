# Vector Search — Theory, Programming, and Examples

**Weeks:** 1–2 (similarity mathematics Day 3; indexes/benchmark Week 2) ·
**Status:** reference doc. Reading ≠ mastered; Day 3 similarity library
and Week 2 benchmark are the evidence.

**How to use code examples here:** reading examples showing shapes and
idioms. Your Day 3 library + tests must be implemented by you.

## 1. Theory

### 1.1 Three similarity measures (formalized Day 3)

For vectors $A$, $B$ with components $a_i, b_i$:

- **Dot product:** $A \cdot B = \sum_i a_i b_i$ — large when vectors point
  the same way *and* are long.
- **Cosine similarity:** $\cos(A,B) = \frac{A \cdot B}{||A||\,||B||}$ —
  angle only: 1 = same direction, 0 = unrelated, −1 = opposite.
- **Euclidean distance:** $\sqrt{\sum_i (a_i-b_i)^2}$ — straight-line
  distance; *smallest* = most similar.

**Key fact you’ll prove/test Day 3:** if all vectors are unit-normalized,
dot product and cosine similarity produce identical rankings, because
the denominators are all 1. Unnormalized, they can disagree — magnitude
starts voting.

### 1.2 Exact search and top-K

**Exact (brute-force) search:** score the query against every vector,
sort descending, take top-K. Simple, correct, and fine for thousands of
vectors (our Week 1 engine). Cost grows linearly in count × dimensions.

Memory estimate (arithmetic, not a benchmark): storing `n` float32
vectors of dimension `d` ≈ `n × d × 4` bytes. 500 × 384 × 4 ≈ 0.77 MB —
tiny. At 10M × 1024 it’s ~41 GB, which is why indexes exist.

### 1.3 Approximate nearest neighbor (ANN)

Indexes trade a little accuracy for large speed/memory wins: they
likely (not certainly) find the true nearest neighbors, much faster.
You measure that trade-off in Week 2 (recall of the index vs. exact
search, latency) instead of assuming it. Families to recognize:
graph-based (e.g. HNSW), clustering/inverted-file (IVF), quantization
(compressed vectors). Details are Week 2 study; the engineering point
now: **an index is a measured approximation, not magic.**

### 1.4 Vector databases

Systems like Qdrant or pgvector (introduced Week 2+, *after* NumPy exact
search) add: persistence, metadata **filtering** (search only within a
category/tenant/permission set), and scale. A collection’s dimension is
fixed at creation and must match the embedding model — changing model
means re-indexing everything.

## 2. Required programming knowledge

- NumPy: `@` matrix-vector multiplication (all scores in one operation), `np.linalg.norm`, descending sort (`np.argsort`), slicing top-K
- Float32 vs float64 memory; shape discipline (`(384,)`, `(n, 384)`)
- Edge cases: zero vectors (division by zero), empty corpus, K > corpus size, ties
- pytest: arrange–act–assert; test identical / orthogonal / opposite vectors (Day 3 deliverable)

## 3. Code examples (reading examples)

All-scores-at-once with a normalized matrix (shape teaching, not your Day 4 engine):

```python
import numpy as np

# documents: (n, 384) unit-normalized; query: (384,) unit-normalized
scores = documents @ query                 # (n,) cosine similarities
top_k_idx = np.argsort(scores)[::-1][:5]   # descending, first 5
top_pairs = [(int(i), float(scores[i])) for i in top_k_idx]
```

Memory estimate:

```python
bytes_used = n_docs * dims * 4  # float32
```

Reading JSONL/JSON records into typed documents (pattern from Day 4):

```python
import json
from pathlib import Path

raw = json.loads(Path("data/documents.json").read_text(encoding="utf-8"))
```

## 4. Common pitfalls

- Sorting ascending and returning the *least* similar items.
- Mixing normalized documents with an unnormalized query (or vice versa).
- Cosine on a zero vector → NaN scores silently poisoning rankings.
- Reporting ANN quality without comparing against exact search on the same queries.

## 5. Evidence required to mark mastered

- [ ] Day 3: similarity functions implemented by learner + unit tests (identical/orthogonal/opposite; normalized vs not)
- [ ] Explanation of when dot product ≡ cosine ranking
- [ ] Week 2: exact-vs-approximate benchmark with recorded settings (`experiments/embedding-models/`)

## Related

`embeddings.md` · `week-01/lessons/day-03-vector-mathematics-and-similarity.md` · `experiments/embedding-models/`
