# Roadmap

Summary of `docs/RAG_Engineering_Learning_Plan.md` — the canonical plan.
If this file and the plan ever disagree, the plan wins.

**Duration:** 20 weeks · **Commitment:** ~20 hours/week (~400 hours)
**Stack:** Python (AI/RAG) + C# / ASP.NET Core (enterprise integration), free/open-source first
**Starting level:** Has built basic RAG applications

## Weekly time allocation (default)

| Activity | Hours |
| --- | ---: |
| Concepts and theory | 4 |
| Official documentation and research | 2 |
| Hands-on exercises | 5 |
| Project development | 6 |
| Testing and evaluation | 2 |
| Notes and review | 1 |
| **Total** | **20** |

## Twenty-week curriculum

| Week | Topics | Practical outcome | Project |
| ---: | --- | --- | --- |
| 1 | Embeddings, tokenization, vector mathematics, similarity | Semantic search engine | [`semantic-search`](../projects/semantic-search/README.md) |
| 2 | Embedding models, vector indexes, exact and approximate nearest-neighbor search | Vector search benchmark | [`semantic-search`](../projects/semantic-search/README.md) |
| 3 | Document parsing, cleaning, chunking, metadata, ingestion | Document processing pipeline | [`custom-rag`](../projects/custom-rag/README.md) |
| 4 | Retrieval pipeline, prompt construction, grounding, citations | Custom RAG engine | [`custom-rag`](../projects/custom-rag/README.md) |
| 5 | BM25, sparse and dense retrieval, hybrid search | Hybrid search prototype | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 6 | Reranking, reciprocal rank fusion, query rewriting | Retrieval optimizer | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 7 | Multi-query retrieval, parent-child retrieval, contextual retrieval | Advanced RAG pipeline | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 8 | Evaluation datasets, relevance labels, ground truth | RAG evaluation dataset | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 9 | Precision, recall, MRR, NDCG, faithfulness, answer relevance | Evaluation framework | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 10 | Experiments, error analysis, retrieval and generation optimization | RAG benchmark report | [`advanced-rag`](../projects/advanced-rag/README.md) |
| 11 | FastAPI, ASP.NET Core integration, streaming | RAG service API | [`production-rag`](../projects/production-rag/README.md) |
| 12 | Queues, background workers, caching, asynchronous ingestion | Async ingestion pipeline | [`production-rag`](../projects/production-rag/README.md) |
| 13 | Authentication, authorization, document permissions, prompt-injection defense | Secure RAG backend | [`production-rag`](../projects/production-rag/README.md) |
| 14 | Tool calling, agents, planning, LangGraph | Agentic RAG prototype | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 15 | Knowledge graphs, entity extraction, graph retrieval | Graph RAG prototype | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 16 | Multi-hop, adaptive, corrective, and multimodal RAG | Advanced RAG application | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 17 | Multi-tenancy, tenant isolation, document-level access control | Tenant-aware RAG | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 18 | Distributed architecture, scaling, storage, ingestion throughput | Distributed ingestion design | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 19 | Observability, reliability, cost and latency optimization | Monitoring and operations | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 20 | Integration, deployment, testing, documentation | Enterprise RAG capstone | [`enterprise-rag`](../projects/enterprise-rag/README.md) |

Each week has its own folder (`week-01/` … `week-20/`) with a README
derived from this table. Week 1 is detailed day by day in
[`week-01/README.md`](../week-01/README.md).

## Major projects

One evolving codebase where possible; each project reuses and improves
the previous one.

1. **Semantic Search Engine** (Weeks 1–2) — retrieval without an LLM; benchmark report.
2. **Custom RAG Engine** (Weeks 3–4) — pipeline from first principles; no high-level RAG framework.
3. **Advanced RAG Platform** (Weeks 5–10) — better retrieval, measured; reproducible benchmarks.
4. **Production RAG Service** (Weeks 11–13) — FastAPI + ASP.NET Core, streaming, async ingestion, auth, security tests.
5. **Enterprise Knowledge Platform** (Weeks 14–20) — agentic/graph/multimodal prototypes, multi-tenancy, observability, capstone.

## Technology stack (plan §4)

- **Languages/frameworks:** Python (embeddings, retrieval, evaluation, AI services), C# / ASP.NET Core (APIs, identity, authorization, orchestration), Next.js (optional UI), FastAPI (Python service layer)
- **Models/libraries:** Sentence Transformers, Hugging Face Transformers, PyTorch, FastEmbed, Ollama (local)
- **Storage/infrastructure:** PostgreSQL, pgvector, Qdrant, Redis, RabbitMQ, MinIO or another S3-compatible store, Docker
- **Frameworks introduced only after fundamentals:** LangChain, LlamaIndex, LangGraph
- **Evaluation/observability:** Ragas, DeepEval, Langfuse, OpenTelemetry

**Responsibility split:** Python does AI processing (embeddings, retrieval, reranking, evaluation); ASP.NET Core owns identity, authorization, business logic, and public APIs; PostgreSQL holds application/tenant/document metadata; Qdrant or pgvector holds vectors; RabbitMQ carries async ingestion jobs; Next.js is the UI.

**Learning principle:** implement core concepts yourself before relying on frameworks; local/open-source models by default; paid APIs only when a specific experiment requires them.
