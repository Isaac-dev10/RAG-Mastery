# Roadmap

Summary of `docs/RAG_Engineering_Learning_Plan.md` — the canonical plan
(Weeks 1–13 and the content of Weeks 16–22) — extended by **Module 6 —
Real-Time Data Processing & Log Intelligence** (Weeks 14–15, added
2026-12-24; see [`technical-decisions.md`](technical-decisions.md) TD-007).
If this file and the plan disagree on pre-existing content, the plan wins;
Module 6 is governed by TD-007.

**Duration:** 22 weeks · **Commitment:** ~20 hours/week (~440 hours)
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

## Twenty-two-week curriculum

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
| 14 | Streaming architecture, events, producers/consumers, incremental ingestion, duplicates/retries/ordering | Real-time ingestion pipeline connected to the RAG engine | [`real-time-log-intelligence`](../projects/real-time-log-intelligence/README.md) |
| 15 | Log formats, JSON/text parsing, normalization, enrichment, error classification, correlation IDs, PII redaction, time-aware hybrid retrieval | Log intelligence system answering questions about application failures | [`real-time-log-intelligence`](../projects/real-time-log-intelligence/README.md) |
| 16 | Tool calling, agents, planning, LangGraph | Agentic RAG prototype | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 17 | Knowledge graphs, entity extraction, graph retrieval | Graph RAG prototype | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 18 | Multi-hop, adaptive, corrective, and multimodal RAG | Advanced RAG application | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 19 | Multi-tenancy, tenant isolation, document-level access control | Tenant-aware RAG | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 20 | Distributed architecture, scaling, storage, ingestion throughput | Distributed ingestion design | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 21 | Observability, reliability, cost and latency optimization | Monitoring and operations | [`enterprise-rag`](../projects/enterprise-rag/README.md) |
| 22 | Integration, deployment, testing, documentation | Enterprise RAG capstone | [`enterprise-rag`](../projects/enterprise-rag/README.md) |

Each week has its own folder (`week-01/` … `week-22/`) with a README
derived from this table. Week 1 is detailed day by day in
[`week-01/README.md`](../week-01/README.md).

## Major projects

One evolving codebase where possible; each project reuses and improves
the previous one.

1. **Semantic Search Engine** (Weeks 1–2) — retrieval without an LLM; benchmark report.
2. **Custom RAG Engine** (Weeks 3–4) — pipeline from first principles; no high-level RAG framework.
3. **Advanced RAG Platform** (Weeks 5–10) — better retrieval, measured; reproducible benchmarks.
4. **Production RAG Service** (Weeks 11–13) — FastAPI + ASP.NET Core, streaming, async ingestion, auth, security tests.
5. **Real-Time Log Intelligence Platform** (Weeks 14–15) — continuous log/event ingestion, incremental indexing, time-aware log RAG.
6. **Enterprise Knowledge Platform** (Weeks 16–22) — agentic/graph/multimodal prototypes, multi-tenancy, observability, capstone.

## Module 6 — Real-Time Data Processing & Log Intelligence

Duration: 2 weeks (40 hours). Placed after Production RAG (Weeks 11–13)
and before Agents and Enterprise RAG (Weeks 16–22). Enterprise RAG
systems should not only answer questions from static documents: they must
process continuously changing information, application events, and
operational logs. This module is core RAG engineering, not an optional
advanced topic — it bridges RAG with incident investigation,
security-event analysis, and operational intelligence.

### Objectives

- Understand real-time streaming and event-driven architecture.
- Build continuous data ingestion pipelines.
- Process application and infrastructure logs.
- Parse, normalize, enrich, and classify log records.
- Integrate streaming ingestion with RAG.
- Implement incremental embedding and indexing.
- Support time-aware and metadata-filtered retrieval.
- Monitor ingestion and retrieval pipelines.

### Week 14 — Real-Time Data Processing

| Day | Topic | Practical task |
| --- | --- | --- |
| 1 | Streaming architecture | Understand events, producers, consumers, and queues. |
| 2 | Message processing | Build a RabbitMQ producer and consumer using Python. |
| 3 | Incremental ingestion | Process incoming events and generate embeddings. |
| 4 | Data consistency | Handle duplicates, retries, ordering, and failed messages. |
| 5 | Real-time retrieval | Build an API that retrieves newly ingested information. |

Topics:
1. Streaming fundamentals and event-driven architecture.
2. Producers, consumers, message brokers, and queues.
3. RabbitMQ implementation with Python.
4. Incremental ingestion and embedding generation.
5. Idempotency, retries, ordering, and failure handling.

Deliverable:
A real-time ingestion pipeline connected to the RAG engine.

### Week 15 — Log Processing and Log-Based RAG

| Day | Topic | Practical task |
| --- | --- | --- |
| 1 | Log fundamentals | Study application logs, severity levels, formats, and timestamps. |
| 2 | Log parsing | Parse JSON logs, text logs, and exception stack traces. |
| 3 | Log enrichment | Add service names, environment, correlation IDs, and metadata. |
| 4 | Log indexing | Store structured log records and selectively embed useful content. |
| 5 | Log intelligence | Build a RAG API that answers questions about application errors. |

Topics:
1. Application and infrastructure log formats.
2. JSON and unstructured log parsing.
3. Log normalization and enrichment.
4. Error classification and stack-trace processing.
5. Timestamp and correlation ID management.
6. PII detection and redaction.
7. Structured log storage and semantic indexing.
8. Time-aware hybrid retrieval.
9. Log-based RAG evaluation.

Deliverable:
A Log Intelligence Platform that answers questions
using recent and historical application logs.

**Architectural principle:** not every log line should become an
embedding. Keep structured fields (timestamps, severity, service names,
error codes) searchable through database filters; use embeddings for
semantic retrieval over meaningful log messages, exceptions, and incident
summaries.

Target architecture:

```text
Applications / Microservices
          |
          v
  Logs and Events
          |
          v
   Message Broker (RabbitMQ)
          |
          v
   Processing Layer
   - Parsing - Normalization - Enrichment
   - Deduplication - PII Redaction
          |
          v
   Data Classification
       /               \
      v                 v
Structured Storage   Semantic Processing -> Embeddings
      |                 |
      v                 v
 PostgreSQL        Vector Database
       \               /
        \             /
         Retrieval -> RAG Engine -> LLM Response -> User / Dashboard
```

### Required Technologies

- Python
- C# / ASP.NET Core
- RabbitMQ
- PostgreSQL
- Qdrant
- Sentence Transformers
- OpenTelemetry
- Docker
- FastAPI

### Advanced Technologies

- Apache Kafka (learn after RabbitMQ/streaming fundamentals; not needed immediately)
- Stream processing frameworks
- Distributed tracing
- Real-time analytics

### Assessment

The learner must independently:

1. Design a streaming ingestion architecture.
2. Implement a producer and consumer.
3. Build a log processing pipeline.
4. Handle duplicates and failed messages.
5. Implement incremental indexing.
6. Retrieve logs using semantic and metadata search.
7. Demonstrate time-aware retrieval.
8. Evaluate ingestion latency and retrieval quality.

Mastery requires a working implementation,
independent explanation, and demonstrated testing.

## Technology stack (plan §4)

- **Languages/frameworks:** Python (embeddings, retrieval, evaluation, AI services), C# / ASP.NET Core (APIs, identity, authorization, orchestration), Next.js (optional UI), FastAPI (Python service layer)
- **Models/libraries:** Sentence Transformers, Hugging Face Transformers, PyTorch, FastEmbed, Ollama (local)
- **Storage/infrastructure:** PostgreSQL, pgvector, Qdrant, Redis, RabbitMQ, MinIO or another S3-compatible store, Docker; Apache Kafka (advanced, after streaming fundamentals — Weeks 14–15)
- **Frameworks introduced only after fundamentals:** LangChain, LlamaIndex, LangGraph
- **Evaluation/observability:** Ragas, DeepEval, Langfuse, OpenTelemetry

**Responsibility split:** Python does AI processing (embeddings, retrieval, reranking, evaluation); ASP.NET Core owns identity, authorization, business logic, and public APIs; PostgreSQL holds application/tenant/document metadata; Qdrant or pgvector holds vectors; RabbitMQ carries async ingestion jobs; Next.js is the UI.

**Learning principle:** implement core concepts yourself before relying on frameworks; local/open-source models by default; paid APIs only when a specific experiment requires them.
