# Project 5 — Real-Time Log Intelligence Platform (Weeks 14–15)

Roadmap Module 6 (`docs/roadmap.md`, TD-007). **Goal:** continuously
receive application logs, process them, index the relevant parts, and
answer natural-language questions about failures — recent and historical.

Builds on Project 4 (Production RAG Service): same streaming/async
foundations, now fed by a live event stream instead of uploaded files.

## Architecture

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

**Principle:** not every log line becomes an embedding. Timestamps,
severity, service names, and error codes stay as structured fields in
PostgreSQL (filterable); embeddings cover meaningful messages,
exceptions, and incident summaries.

## Example questions it must answer

- Why did the authentication service fail recently?
- Show me errors related to SQL Server connection failures.
- What happened before this API returned HTTP 500?
- Are there recurring errors in the payment service?
- Compare today's errors with yesterday's errors.
- Find logs related to a specific correlation ID.

## Acceptance criteria

- [ ] Receive logs continuously via a message broker (RabbitMQ first; Kafka later).
- [ ] Parse structured (JSON) and unstructured (text/stack-trace) logs.
- [ ] Preserve timestamps and metadata (service, environment, severity, correlation ID).
- [ ] Handle duplicate and failed messages (idempotency, retries, dead-letter queue).
- [ ] Generate embeddings for selected log content only.
- [ ] Retrieve with semantic **and** structured search; filter by time, service, severity.
- [ ] Generate grounded answers citing source logs.
- [ ] Measure ingestion latency and retrieval quality (never invent numbers).

## Stack

Python workers · C# / ASP.NET Core APIs · RabbitMQ · PostgreSQL ·
Qdrant · Sentence Transformers · OpenTelemetry · Docker · FastAPI.
Kafka is an advanced follow-up after streaming fundamentals.

## Status

- [ ] Not started. Weeks 14–15; theory in
  `docs/knowledge-base/real-time-logs.md`.
