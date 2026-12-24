# Embeddings — Theory, Programming, and Examples

**Weeks:** 1–2 · **Status:** reference doc. Day 1 concepts were taught
2026-12-23; **not mastered** until the Day 1 exercises + knowledge check
and the Day 2 generator are demonstrated (`sessions/week-01/day-01.md`).
Reading this file completes nothing by itself.

**How to use code examples here:** they are *reading examples* that show
shapes and APIs. Your exercise implementations must be written by you —
copying these into a deliverable does not count as evidence of learning.

## 1. Theory

### 1.1 Vectors and embedding spaces

- A **vector** is an ordered list of numbers; geometrically, a point (or arrow) in a space.
- An **embedding** is a vector produced by a model to represent text
  meaning. Semantically similar texts should land near each other.
- A model producing 384 numbers per sentence lives in a 384-dimensional
  space. You cannot visualize it, but “near/far” still works: distances
  and angles between points encode similarity.
- Each dimension is a **learned feature**. Dimensions have no individual
  human names (“database-ness” is a convenient fiction, not a fact).

### 1.2 Tokenization (Week 1, Day 2)

Models don’t read characters or whole words; they read **tokens**
(subword pieces) mapped to integer IDs via a fixed vocabulary.

- “Authentication” might become several tokens; rare words split into
  pieces the model saw during training.
- Every model has a **maximum sequence length** — longer input is
  truncated, which is one reason chunking (see `chunking.md`) exists.
- Padding aligns sequences of different lengths; real content vs. pad
  tokens are distinguished by an attention mask.

### 1.3 From tokens to a sentence vector

Conceptual pipeline of a transformer encoder model:

1. Tokens → token IDs → learned token vectors + position information.
2. Transformer layers let each token’s representation absorb *context*
   from neighboring tokens (attention, at concept level: weighted mixing
   of information across the sequence). Output per token: a **hidden state**.
3. **Pooling** collapses token vectors into one sentence vector
   (mean pooling over real tokens, or a special `[CLS]` token).
4. The result is the **sentence embedding**.

Word embeddings represent one word out of context; sentence embeddings
represent the whole sentence, so word order and context matter — which
is what search needs.

### 1.4 How embeddings learn meaning

Training shows the model pairs that should be close (a sentence and a
paraphrase; a question and its answer) and pairs that should be far, and
adjusts parameters until similar texts produce similar vectors. This is
**contrastive learning** in essence: pull positives together, push
negatives apart. No hand-written rules — the space’s geometry is learned
from examples of “these belong together.”

### 1.5 Normalization

**Normalizing** a vector scales it to unit length: `v / ||v||`.
Direction stays, magnitude becomes 1 for every vector. Later (Day 3)
you’ll see why this matters: on unit vectors, dot product and cosine
similarity rank identically.

### 1.6 Choosing a model

Criteria (Week 2 benchmarking makes this empirical, not guessed):
language/domain fit, vector dimensions (memory/speed vs. expressiveness),
maximum input length, inference speed on your hardware, license, and
*measured* retrieval quality on your own labeled queries. Planned Week 1
model: `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions) —
see TD-004 in `docs/technical-decisions.md`.

### 1.7 Limitations

- Similarity is statistical, not logical: antonyms on the same topic
  (“increase” vs. “decrease SQL performance”) can be close.
- Close ≠ relevant ≠ true. Embeddings filter candidates; they don’t verify.
- A different model = a different space. Never compare vectors across models.
- Long texts truncate; domain shift (code, legal, other languages) degrades quality.

## 2. Required programming knowledge

- Python environment: `venv`, `pip`, recording versions (Day 2 setup in `week-01/lessons/day-02-embedding-models-and-tokenization.md`)
- NumPy arrays: shape, dtype, batch encoding (`(n_sentences, dimensions)`)
- Typed dataclasses for documents/results; JSON loading
- Functions with type hints; keeping model loading separate from search logic

## 3. Code examples (reading examples)

Installed Day 2 (`pip install sentence-transformers numpy pandas matplotlib`); explain each dependency before use:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
embeddings = model.encode(
    ["How do I reset my password?", "I forgot my login credentials."],
    normalize_embeddings=True,
)
print(embeddings.shape)  # (2, 384) — 2 sentences, 384 dimensions each
```

A document shape you’ll reuse all program (from plan §7):

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    id: str
    title: str
    content: str
    category: str
    source: str
```

Normalizing one vector (illustrative one-liner; your Day 2/3 work uses it properly):

```python
import numpy as np

unit = v / np.linalg.norm(v)  # same direction, length 1
```

## 4. Common pitfalls

- Comparing embeddings from two different models (meaningless numbers).
- Forgetting truncation: stuffing a whole book into one embedding.
- Assuming dimensions are interpretable features.
- Trusting similarity scores as absolute truth instead of a ranking.

## 5. Evidence required to mark mastered

- [ ] Day 1: own-words note + keyword-trap pairs + knowledge check (`sessions/week-01/day-01.md`)
- [ ] Day 2: embedding generator written by the learner; can explain tokenization, pooling, normalization
- [ ] Week 2: model comparison measured on labeled queries (`experiments/embedding-models/`)

## Related

`vector-search.md` · `docs/concepts.md` · `week-01/lessons/day-01-embedding-fundamentals.md` · `week-01/lessons/day-02-embedding-models-and-tokenization.md`
