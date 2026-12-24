# Week 01 Project — Semantic Search Engine

Plan §7 (Day 4) suggested structure. Code is written by the learner
day by day (Day 2: embedding generator, Day 3: similarity + tests,
Day 4: search engine, Day 5: evaluation + API + C# client) — folders
are created empty on purpose; add modules as each day's deliverable lands.

```text
project/
├── data/
│   └── documents.json      # ≥500 records: id, title, content, category, source
├── embeddings/
│   ├── model.py            # embedding generator (Day 2)
│   └── similarity.py       # cosine / dot product / Euclidean (Day 3)
├── retrieval/
│   └── search.py           # top-k NumPy exact search (Day 4)
├── evaluation/
│   └── metrics.py          # Precision@K, Recall@K, MRR (Day 5)
├── api/
│   └── main.py             # FastAPI POST /search (Day 4 optional, Day 5 required)
├── tests/                  # unit tests for similarity (Day 3) and metrics (Day 5)
└── README.md               # architecture, limitations, measured results (Day 5)
```

Constraints: NumPy exact search only this week — no Qdrant, LangChain,
or LlamaIndex (plan §7). Python uses type hints; record library/model
versions here so results stay reproducible.

Project continues into Week 2 as
[`projects/semantic-search/`](../../projects/semantic-search/README.md).
