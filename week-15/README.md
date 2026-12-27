# Week 15 - Log processing and log-based RAG (Module 6)

Source: `docs/roadmap.md` Module 6 (TD-007). The canonical plan does not cover this module.
Time: 20 hours — theory 4, docs/research 2, exercises 5, project 6, testing/evaluation 2, notes/review 1.

## Topics

- Log fundamentals
- JSON/text parsing and stack traces
- Enrichment: service, environment, correlation IDs
- Structured storage and selective embedding
- Log-intelligence RAG API

Principle: not every log line becomes an embedding — structured fields (timestamp, severity, service, error code) stay filterable in PostgreSQL; embeddings cover meaningful messages, exceptions, and incident summaries.

## Day plan

| Day | Focus |
|---|---|
| 1 | Log fundamentals |
| 2 | JSON/text/stack-trace parsing |
| 3 | Enrichment: service, environment, correlation IDs |
| 4 | Structured storage + selective embedding |
| 5 | Log-intelligence RAG API |

## Practical outcome

System answering questions about application failures from recent and historical logs.

## Project

[`projects/real-time-log-intelligence/`](../projects/real-time-log-intelligence/README.md) — Project 5 - Real-Time Log Intelligence Platform (Weeks 14-15).

## Acceptance

- [ ] Explain this week's topics in your own words (knowledge check not skipped).
- [ ] Complete the practical outcome above; you implement the first version, the instructor reviews.
- [ ] Record evidence (code, tests, measured results) in `docs/learning-progress.md`.

## Notes

_To be filled in during the week._
