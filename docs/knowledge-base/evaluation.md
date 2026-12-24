# Evaluation — Theory, Programming, and Examples

**Weeks:** 1 (basic P@K/R@K/MRR), 8–10 (full framework) · **Status:**
reference doc. First measured baseline is Week 1 Day 5; the full
framework is Weeks 8–10 evidence. **Never report assumed scores.**

## 1. Theory

### 1.1 Datasets before metrics

Evaluation needs **ground truth**: test queries with human-marked
relevant document/chunk IDs (**relevance labels**). Rules:

- Label before tuning (otherwise you fit your prejudices).
- Cover paraphrases, exact-ID queries, unanswerable queries.
- Keep a held-out spirit: don’t tune on the same queries you report.
- Version the dataset with the experiment (record its size/settings).

### 1.2 Retrieval metrics

Given retrieved top-K and the relevant set:

- **Precision@K** = relevant retrieved ÷ K — “of what I returned, how much was useful?”
- **Recall@K** = relevant retrieved ÷ all relevant — “of what existed, how much did I find?”
- **MRR** = mean over queries of 1/rank of first relevant result — rewards ranking the first hit early.
- **NDCG@K** — like precision but position-discounted and relevance-weighted:
  gains at top ranks count more, graded relevance (highly > marginally) counts more.

Precision and recall trade off as K grows; always report K and the dataset.

### 1.3 Generation-side quality

- **Faithfulness:** every claim supported by retrieved context (hallucination check).
- **Answer relevance:** addresses the question actually asked.
- **Context relevance:** retrieved chunks were actually needed.
LLM-as-judge tools (Ragas, DeepEval — Weeks 9–10) automate approximations
of these; judges are themselves fallible, so spot-check their verdicts.

### 1.4 Error analysis (Week 10)

Aggregate scores hide failure modes. Classify failures: chunking split
the answer, embedding missed paraphrase, BM25 needed exact term,
reranker buried the gold chunk, prompt ignored context, model
hallucinated despite context. Fix the *class*, then re-measure.
Change one variable per experiment; a benchmark report (Week 10)
records config + metrics so runs are comparable and reproducible.

## 2. Required programming knowledge

- Sets/dicts for relevance judgments; ranked-list handling
- JSONL dataset format (one query record per line)
- Careful aggregation: means over queries, empty-relevant edge cases
- Reproducibility tables (model, settings, K, dataset size) per `experiments/*/README.md`

## 3. Code examples (reading examples)

Dataset record shape:

```json
{"query": "How do I reset my password?", "relevant_ids": ["doc-001", "doc-042"]}
```

Precision/recall arithmetic on sets (illustrative):

```python
def precision_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    hits = len(set(retrieved[:k]) & relevant)
    return hits / k

def recall_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    if not relevant:
        return 0.0
    hits = len(set(retrieved[:k]) & relevant)
    return hits / len(relevant)
```

MRR intuition: first relevant at rank 1 → 1.0; rank 2 → 0.5; rank 5 → 0.2; absent → 0.

## 4. Common pitfalls

- Tiny/unrepresentative test sets; tuning on the test queries.
- Reporting one metric without K, dataset size, or config.
- LLM-judge scores accepted without spot-checks.
- “Improved after change” claims from non-identical datasets/settings.

## 5. Evidence required to mark mastered

- [ ] Day 5 baseline: 20 labeled queries, P@K/R@K/MRR measured and recorded
- [ ] Weeks 8–9: evaluation dataset + framework (incl. NDCG, faithfulness) implemented by learner
- [ ] Week 10: benchmark report with error analysis driving one measured optimization

## Related

`retrieval.md` · `week-08/` · `week-09/` · `week-10/` · `projects/advanced-rag/`
