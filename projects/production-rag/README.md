# Project 4 — Production RAG Service (Weeks 11–13)

Plan §6. **Goal:** build a production-oriented backend.
Weeks: [`week-11`](../../week-11/README.md) · [`week-12`](../../week-12/README.md) · [`week-13`](../../week-13/README.md)

## Features

- FastAPI RAG service with ASP.NET Core integration.
- Streaming responses.
- Asynchronous document ingestion; background workers and queues.
- Authentication and authorization; document-level access control.
- Caching, retries, and rate limits.
- Structured logging and tracing.
- Security tests, including prompt-injection and data-access tests.

Responsibility split (plan §5): Python = AI processing; ASP.NET Core =
identity, authorization, business logic, public APIs; PostgreSQL =
metadata/tenants; Qdrant or pgvector = vectors; RabbitMQ = ingestion jobs.

## Deliverable

A secure RAG backend that can be consumed by a separate application.

## Status

- [ ] Not started. Builds on Project 3 (advanced RAG platform).
