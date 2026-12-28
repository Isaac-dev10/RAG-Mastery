# RAG-Mastery — NotebookLM Resource Library

**Save this file in your repository as:** `RAG-Mastery/resources/notebooklm-sources.md`

This catalogue follows the 20-week RAG Engineering roadmap. Create four focused NotebookLM notebooks rather than putting every source into one large notebook. Add core sources first; add research papers and framework documentation when the relevant week begins.

## 1. Notebook: RAG Foundations and Semantic Search
**Roadmap:** Weeks 1–4 | **Project:** Semantic Search Engine → Custom RAG Engine

| Resource | What to learn from it |
|---|---|
| [Introduction to Information Retrieval — Stanford](https://nlp.stanford.edu/IR-book/) | Search fundamentals, indexing, vector-space retrieval, term weighting, and evaluation. Use selected chapters. |
| [Hugging Face Course](https://huggingface.co/learn/nlp-course/) | NLP, tokenizers, Transformers, datasets, and the Hugging Face ecosystem. |
| [PyTorch — Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) | Tensors, datasets, model building, autograd, optimization. Optional foundation; you do not need to train a model in Week 1. |
| [Sentence Transformers — Quickstart](https://www.sbert.net/docs/quickstart.html) | Generate embeddings; understand bi-encoders and cross-encoders. |
| [Sentence Transformers — Semantic Search](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html) | Corpus/query embeddings and symmetric versus asymmetric search. |
| [MTEB — Benchmark overview](https://huggingface.co/blog/mteb) | Why embedding models need task-based evaluation. |
| [MTEB leaderboard](https://leaderboard.mteb.org/) | Compare current embedding-model benchmark results; treat these as one signal, not a substitute for testing your corpus. |
| [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) | Foundational RAG paper and architecture. |
| [Dense Passage Retrieval for Open-Domain Question Answering](https://aclanthology.org/2020.emnlp-main.550/) | Dense dual-encoder retrieval and its relationship to lexical retrieval. |
| [LangChain — Text Splitter Integrations](https://docs.langchain.com/oss/python/integrations/splitters) | Chunking strategies. Read after implementing a simple splitter yourself; do not let a framework hide the fundamentals. |

**Ask this notebook:** Explain embeddings, vector dimensions, tokenization, cosine similarity, normalization, BM25 versus dense retrieval, bi-encoders versus cross-encoders, and chunking trade-offs. Require worked examples and source citations.

## 2. Notebook: Retrieval, Reranking, and Evaluation
**Roadmap:** Weeks 5–10 | **Project:** Advanced RAG Platform

| Resource | What to learn from it |
|---|---|
| [Qdrant — Hybrid and Multi-Stage Queries](https://qdrant.tech/documentation/search/hybrid-queries/) | Combine dense, sparse, and full-text search; multi-stage candidate retrieval and reranking. |
| [Reciprocal Rank Fusion — original paper record](https://research.google/pubs/reciprocal-rank-fusion-outperforms-condorcet-and-individual-rank-learning-methods/) | Combine ranked result lists without directly comparing their raw scores. |
| [Sentence Transformers — Retrieve and Re-Rank](https://sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html) | Two-stage retrieval and cross-encoder reranking. |
| [Sentence Transformers — CrossEncoder API](https://www.sbert.net/docs/package_reference/cross_encoder/model.html) | Pairwise relevance scoring and implementation details. |
| [BEIR — paper](https://arxiv.org/abs/2104.08663) | Compare lexical, dense, sparse, late-interaction, and reranking systems across diverse retrieval datasets. |
| [BEIR — code and datasets](https://github.com/beir-cellar/beir) | Reproducible retrieval experiments and evaluation. |
| [RAGAS — Automated Evaluation of RAG](https://arxiv.org/abs/2309.15217) | Evaluation dimensions for retriever and generator components. |
| [Ragas — Available Metrics](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/) | Context precision/recall, faithfulness, response relevancy, and other metrics. |
| [DeepEval — RAG Evaluation Quickstart](https://deepeval.com/docs/getting-started-rag) | Practical, test-oriented evaluation of retrieval and generation. |

**Further reading — add in the relevant week:**

- [ColBERT paper](https://arxiv.org/abs/2004.12832) — token-level late interaction retrieval.
- [HyDE paper](https://aclanthology.org/2023.acl-long.99/) — hypothetical-document query expansion.
- [RAPTOR paper](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8a2acd174940dbca361a6398a4f9df91-Abstract-Conference.html) — hierarchical retrieval through recursive clustering and summarization.
- [Self-RAG paper](https://arxiv.org/abs/2310.11511) — adaptive retrieval and self-critique.

**Ask this notebook:** Compare BM25, dense, sparse, hybrid, and late-interaction retrieval. Explain RRF with a worked example. Design a fair retrieval experiment. Distinguish Precision@K, Recall@K, MRR, NDCG, faithfulness, and answer relevance. Discuss limitations of LLM-as-judge evaluation.

## 3. Notebook: Production RAG, APIs, Data, and Security
**Roadmap:** Weeks 11–13, with selected Weeks 17–19 topics | **Project:** Production RAG Service

| Resource | What to learn from it |
|---|---|
| [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) | Build the Python retrieval/AI service. |
| [FastAPI — Background Tasks](https://fastapi.tiangolo.com/tutorial/background-tasks/) | Post-response tasks; compare with a durable queue for long-running ingestion. |
| [FastAPI — Security](https://fastapi.tiangolo.com/tutorial/security/first-steps/) | Authentication and OAuth2 building blocks. |
| [ASP.NET Core Documentation](https://learn.microsoft.com/aspnet/core/) | C# API layer, authentication, authorization, hosted services, and integration. |
| [RabbitMQ Tutorials](https://www.rabbitmq.com/tutorials) | Work queues, routing, pub/sub, and messaging patterns; includes C# examples. |
| [Docker Compose](https://docs.docker.com/compose/) | Run API, database, vector store, cache, and workers as a reproducible local stack. |
| [pgvector](https://github.com/pgvector/pgvector) | PostgreSQL vector search; exact search, HNSW, and IVFFlat indexes. |
| [Qdrant — Multitenancy](https://qdrant.tech/documentation/manage-data/multitenancy/) | Tenant separation strategies in a shared vector database. |
| [OWASP — RAG Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/RAG_Security_Cheat_Sheet.html) | Security from ingestion through retrieval and generation, including document poisoning. |
| [OWASP — LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) | Prompt injection risks; RAG does not eliminate these vulnerabilities. |
| [OpenTelemetry — Python](https://opentelemetry.io/docs/languages/python/) | Traces, metrics, and logs for Python services. |
| [OpenTelemetry — .NET](https://opentelemetry.io/docs/languages/dotnet/) | Instrument the ASP.NET Core side and trace requests across services. |
| [Redis — Data Types](https://redis.io/docs/latest/develop/data-types/) | Caching, streams, and data structures; adopt only what the design requires. |

**Ask this notebook:** Design a document-ingestion lifecycle; decide what belongs in an HTTP request versus a durable worker; design tenant/document authorization; threat-model prompt injection and document poisoning; design retry, idempotency, dead-letter handling, and distributed tracing.

## 4. Notebook: Agents, GraphRAG, and Advanced Architectures
**Roadmap:** Weeks 14–20 | **Project:** Enterprise Knowledge Platform

| Resource | What to learn from it |
|---|---|
| [LangGraph Overview](https://docs.langchain.com/oss/python/langgraph/overview) | State-based workflows, persistence, durable execution, streaming, and human-in-the-loop control. |
| [Microsoft GraphRAG — Indexing Overview](https://github.com/microsoft/graphrag/blob/main/docs/index/overview.md) | Extract entities, relationships, and claims; build communities and summaries. |
| [Microsoft GraphRAG — Query Overview](https://github.com/microsoft/graphrag/blob/main/docs/query/overview.md) | Local, global, and DRIFT search approaches. |
| [Microsoft GraphRAG repository/status](https://github.com/microsoft/graphrag) | Research implementation and project status. **Caution:** the repository currently describes the project as largely in maintenance mode; use it to study ideas, not as the assumed default for a new production system. |
| [Self-RAG paper](https://arxiv.org/abs/2310.11511) | Adaptive retrieval, generation, and self-critique. |
| [RAPTOR paper](https://arxiv.org/abs/2401.18059) | Hierarchical retrieval with summaries at multiple levels. |
| [Qdrant — Multitenancy](https://qdrant.tech/documentation/manage-data/multitenancy/) | Revisit tenant isolation and vector-store design. |
| [Docker Compose](https://docs.docker.com/compose/) | Revisit multi-service deployment. |
| [OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/) and [OpenTelemetry .NET](https://opentelemetry.io/docs/languages/dotnet/) | Revisit cross-service observability. |

**Ask this notebook:** When should a deterministic workflow be preferred to an agent? Compare vector RAG and graph retrieval. Design tool use with explicit state, validation, retries, and human approval. Review an enterprise architecture for security, tenant isolation, SLOs, reliability, and cost.

---

## NotebookLM setup and study workflow

Create these notebooks:

1. `RAG-Mastery 01 - Foundations`
2. `RAG-Mastery 02 - Retrieval and Evaluation`
3. `RAG-Mastery 03 - Production and Security`
4. `RAG-Mastery 04 - Agents and Enterprise`

Start with about 8–12 relevant sources in the active notebook; add the further-reading material only when you reach it. Keep the repositories and source docs as the authority for APIs and implementation details.

### Reusable NotebookLM instruction

> Act as a rigorous RAG engineering study assistant. Use supplied sources as primary evidence and cite the source for each important claim. Distinguish documented facts, authors' claims, your inferences, and unresolved questions. When sources disagree, show the disagreement. Explain progressively for a developer experienced with C#, ASP.NET Core, Next.js, Clean Architecture, and CQRS who is learning Python for AI engineering. Prefer free and open-source approaches. Do not invent benchmark results, API behavior, or implementation details. For practical topics, finish with an exercise and acceptance checklist. Do not mark a topic mastered merely because it has been summarized.

### Weekly workflow linking NotebookLM to RAG-Mastery

1. **Before learning:** ask for a concept map, prerequisites, and five questions grounded in the current week's sources.
2. **During learning:** use NotebookLM to compare concepts, but verify APIs and configuration in official docs.
3. **After learning:** write your own explanation first; then ask NotebookLM to identify omissions or inaccuracies.
4. **Checkpoint:** save your own notes and demonstrated outcomes in `sessions/week-XX/` and `docs/learning-progress.md`. Move reusable explanations into `docs/knowledge-base/`.
5. **Experiments:** preserve code, dataset/version, model identifier, configuration, environment, and actual metrics under `experiments/`.

**Important:** NotebookLM is the study/research companion; Git is the durable record for RAG-Mastery. Copy useful notes, decisions, and outcomes into the repository instead of relying on chat or notebook history alone.

## Source maintenance rules

- Prefer official project documentation for APIs and configuration.
- Prefer original conference papers or authors' repositories for research methods.
- Recheck version-sensitive docs when starting a milestone.
- Record when a source was added, why it matters, and any replacement in Git history.
- Do not add every RAG article you find. Add a source only when it answers a roadmap question or supports an experiment.
