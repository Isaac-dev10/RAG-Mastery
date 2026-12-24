# Retrieval and Generation — Theory, Programming, and Examples

**Weeks:** 4–7 (basic pipeline Week 4; hybrid/rerank/rewriting Weeks 5–7) ·
**Status:** reference doc; nothing mastered until pipelines are built and
improvements measured on labeled data (Weeks 8–10).

**How to use code examples here:** reading examples (prompt shapes, fusion
arithmetic). Week 4–7 implementations are yours.

## 1. Theory

### 1.1 The pipeline

```mermaid
flowchart LR
    Q[User question] --> RW[Rewrite / expand]
    RW --> S1[Sparse search]
    RW --> S2[Dense search]
    S1 --> F[Fuse / filter]
    S2 --> F
    F --> RR[Rerank]
    RR --> CTX[Assemble context]
    CTX --> PR[Prompt]
    PR --> GEN[Grounded answer + citations]
```

### 1.2 Sparse retrieval: BM25

Keyword scoring that rewards documents containing query terms, discounted
by how common the term is across the corpus (IDF) and normalized for
document length. Term frequency saturates — the 50th “password” adds
little. Strengths: exact terms, IDs, codes, rare words. Weakness: no
synonyms (“forgot credentials” ≠ “reset password”).

### 1.3 Dense retrieval

Embedding similarity (Weeks 1–2). Strengths: paraphrase. Weaknesses:
exact identifiers, rare tokens, and negation can be mishandled.
Neither sparse nor dense dominates — hence hybrid.

### 1.4 Hybrid search and fusion

Run BM25 + dense, merge rankings. Two fusion styles:

- **Score normalization:** scale each list to [0,1], combine weighted.
  Simple; sensitive to score distributions.
- **Reciprocal Rank Fusion (RRF):** rank-based, robust:
  $\text{RRF}(d) = \sum_{\text{lists}} \frac{1}{k + \text{rank}(d)}$,
  with $k$ a smoothing constant (60 is a common example value, not a law).

### 1.5 Reranking

A **cross-encoder** scores each (query, passage) pair jointly — far more
accurate than independent embeddings, far slower. Pattern: cheap
first-stage retrieval of top-50/100, rerank to top-5/10. You pay latency
to buy precision; Week 6 measures whether it’s worth it on your data.

### 1.6 Query transformation

- **Rewriting:** expand vague queries (“it doesn’t work” → use conversation context).
- **Multi-query:** generate several phrasings, search each, fuse (Week 7).
- **HyDE:** draft a hypothetical answer document, embed *that*, search.
- **Parent-child** and **contextual retrieval:** see `chunking.md` §1.4.

### 1.7 Prompt construction, grounding, citations

The prompt is an engineering artifact: system instruction (“answer only
from the context; if insufficient, say so”), delimited context blocks
with source labels, the question, and a required citation format. Good
prompts demand an explicit **uncertainty response** when evidence is
missing instead of a confident invention. Order context carefully —
models attend unevenly across long contexts. Generation temperature and
context budget are Week 4 experiments, not vibes.

## 2. Required programming knowledge

- Composing small functions into a pipeline (each stage independently testable)
- Result records carrying score + chunk + metadata (for citations/reranking)
- Dict-based rank fusion; stable sorting; filtering by metadata
- String templating for prompts; JSON request/response shapes for the API stage
- Local LLM concepts come later (Ollama, Week 4+); no paid APIs by default

## 3. Code examples (reading examples)

RRF arithmetic on toy ranks (illustrative):

```python
def rrf(rank_lists: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    scores: dict[str, float] = {}
    for ranking in rank_lists:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
```

Prompt shape (Week 4 pattern — your wording and citation policy are yours to design):

```text
SYSTEM: Answer only from the context below. Cite sources as [source_id].
If the context does not contain the answer, reply: "I don't have enough
evidence in the provided sources."

CONTEXT:
[doc-001 · p.4 · Authentication] ...passage text...
[doc-017 · p.2 · Networking] ...passage text...

QUESTION: <user question>
```

Result record (what search stages pass along):

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class SearchResult:
    chunk_id: str
    text: str
    source: str
    score: float
```

## 4. Common pitfalls

- Fusing unnormalized scores from incompatible systems.
- Reranking top-5 (nothing to improve) or top-1000 (latency blowup).
- Prompt with unlabeled context: model can’t cite, can’t abstain cleanly.
- Trusting dense-only search for IDs/codes; trusting BM25-only for paraphrases.
- Changing three stages at once, then being unable to say which helped (Weeks 8–10 fix this with labeled evaluation).

## 5. Evidence required to mark mastered

- [ ] Week 4: grounded answers with citations + uncertainty response on insufficient evidence
- [ ] Weeks 5–7: hybrid/rerank/rewrite gains measured on labeled queries (`experiments/retrieval/`), with latency noted

## Related

`vector-search.md` · `chunking.md` · `evaluation.md` · `week-04/` · `projects/advanced-rag/`
