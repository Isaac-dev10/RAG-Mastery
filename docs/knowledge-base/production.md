# Production RAG Service — Theory, Programming, and Examples

**Weeks:** 11–13 (API Week 11, async ingestion Week 12, security Week 13) ·
**Status:** reference doc; Week 1 Day 5 previews the Python↔C# call.
Nothing here is mastered until the production service exists and its
security tests pass.

## 1. Theory

### 1.1 Service boundary

```mermaid
flowchart LR
    UI[Next.js UI] --> API[ASP.NET Core API<br/>identity, authorization, business logic]
    API --> PY[Python RAG API via FastAPI<br/>embeddings, retrieval, reranking]
    PY --> VS[(Qdrant / pgvector)]
    PY --> PG[(PostgreSQL metadata)]
    UP[Upload] --> OBJ[Object storage]
    OBJ --> MQ[RabbitMQ queue]
    MQ --> WK[Ingestion workers]
    WK --> VS
```

Python owns AI processing; ASP.NET Core owns identity, authorization,
and public APIs. Neither reaches into the other’s data store directly.

### 1.2 APIs and streaming

Request/response contracts (typed schemas, status codes, error bodies)
are the product. **Streaming** returns tokens as generated (SSE-style)
for perceived latency; clients must handle partial answers and errors
mid-stream. Timeouts, retries with backoff, and rate limits protect
both sides.

### 1.3 Asynchronous ingestion

Uploads return immediately with a job ID; a **queue** (RabbitMQ) feeds
**background workers** that parse → chunk → embed → index. Design for:
idempotency (re-running a job is safe), retries + dead-letter handling,
progress/status reporting, and backpressure when workers fall behind.

### 1.4 Security (Week 13, non-optional)

- **Authentication/authorization:** who is calling (ASP.NET Core identity), enforced before RAG work.
- **Document-level permissions:** retrieval must filter by what the caller may see — a perfect answer containing forbidden documents is a breach. Permission filtering belongs in retrieval, per tenant/user/group metadata.
- **Prompt injection:** documents are untrusted input; text inside them
  must never override system instructions. Defenses are layered:
  instruction hierarchy + delimiters, least-privilege tools, output
  checks, and treating retrieved text as data, never commands.
- **Secrets:** configuration via environment; nothing secret in git (see TD-006 note on the NotebookLM Chrome profile).

### 1.5 Operations basics

Structured logs + traces (OpenTelemetry), caching (Redis) for repeated
queries/embeddings, health/readiness endpoints, and cost/latency budgets
per request. Week 19 measures; Week 11–13 builds the hooks.

## 2. Required programming knowledge

- HTTP/JSON contracts; status codes; typed request/response models (Pydantic in FastAPI)
- Python `async`/`await` concepts; background-task boundaries
- C# `async`/`await`, `HttpClient`, `System.Net.Http.Json`, DI concepts for the integration side
- Environment-based config; `.env` locally, never committed
- API testing (request/response assertions) and security test cases (unauthorized doc must not be retrievable)

## 3. Code examples (reading examples)

FastAPI endpoint shape (your Week 1 Day 5 / Week 11 versions are yours to write):

```python
from fastapi import FastAPI
from pydantic import BaseModel

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

@app.post("/search")
def search(req: SearchRequest):
    return {"results": [...]}  # documents with metadata + scores
```

C# client call (plan §7 Day 5 pattern):

```csharp
using System.Net.Http.Json;

using var client = new HttpClient();
var response = await client.PostAsJsonAsync(
    "http://localhost:8000/search",
    new { query = "How do I secure an API?", top_k = 5 });
response.EnsureSuccessStatusCode();
var result = await response.Content.ReadAsStringAsync();
Console.WriteLine(result);
```

Environment config (never hardcode secrets):

```python
import os
api_key = os.environ["RAG_API_KEY"]  # fails loudly if missing — by design
```

## 4. Common pitfalls

- Synchronous ingestion on upload (timeouts, lost uploads).
- Permission checks only in the UI layer (retrieval leaks via API).
- Errors returned as 200-with-stack-trace; no timeouts/retries policy.
- Secrets in source/config committed to git.
- Streaming without an error contract for mid-stream failure.

## 5. Evidence required to mark mastered

- [ ] Week 11: FastAPI service + ASP.NET Core integration + streaming demonstrated
- [ ] Week 12: async ingestion via queue/workers with status + retry behavior
- [ ] Week 13: auth + document-level access enforced in retrieval; prompt-injection and data-access tests pass

## Related

`retrieval.md` · `evaluation.md` · `week-11/` · `week-12/` · `week-13/` · `projects/production-rag/`
