# Advanced Topics and Enterprise RAG — Theory, Programming, and Examples

**Weeks:** 14–20 · **Status:** reference doc. Introduced only after
Weeks 1–13 deliverables; frameworks named here (LangGraph etc.) are
deliberately late in the plan.

## 1. Theory

### 1.1 Agentic RAG (Week 14)

Instead of one retrieve-then-answer pass, an **agent** loops:
plan → act (tool call: search, calculator, SQL…) → observe → repeat →
answer. **Tool calling** = the model emits structured calls; your code
executes them. **LangGraph** models this as a graph of states/nodes —
useful when control flow (loops, branches, retries) outgrows a linear chain.
Risks: runaway loops, cost blowups, untestable behavior — budget steps,
log every action, keep tools least-privilege.

### 1.2 GraphRAG (Week 15)

Extract **entities and relations** from documents into a **knowledge
graph**; retrieval can traverse neighborhoods (“what connects A to B?”)
for multi-hop questions vector similarity misses. Costs: extraction
quality, graph maintenance, index freshness. Prototype first; measure
against vector baseline (Week 10 habits apply).

### 1.3 Adaptive strategies (Week 16)

- **Multi-hop:** retrieve iteratively, feeding results into next query.
- **Adaptive:** route by question type/complexity (simple → 1 pass; hard → agent/graph).
- **Corrective (CRAG-style):** grade retrieved evidence; if poor, fall back (web/expanded search) or abstain.
- **Multimodal:** text/image/audio encoders into shared or fused spaces; captions/embeddings per modality. Same evaluation discipline, more failure modes.

### 1.4 Multi-tenancy (Week 17)

Isolate tenants at every layer: identity → metadata (`tenant_id` on
every record) → index partitions/collections → retrieval filters →
object storage prefixes. Models range pooled (shared tables + filters)
to siloed (separate stores); pooled is cheaper, siloed is stronger —
choose per threat/compliance needs and *test cross-tenant leakage*.

### 1.5 Distributed ingestion and scale (Week 18)

Partition work by document/tenant across workers; design for throughput
(backpressure, batching embeds, autoscaling workers), storage growth
(object store + vector index sizing), and re-indexing on model change.
Design doc first (Week 18 outcome is a *design*), numbers from Week 19.

### 1.6 Observability, reliability, cost (Week 19)

Per-request traces (retrieve/rerank/generate spans), latency percentiles,
token/index costs, quality drift signals from evaluation sets.
Optimization targets the measured bottleneck — usually retrieval or
generation latency — never guesses.

### 1.7 Capstone (Week 20)

Integrate Weeks 11–19 into the enterprise platform; acceptance =
working system + architecture docs + security controls + evaluation
results + ops guidance. No new theory Week 20 — integration discipline.

## 2. Required programming knowledge

- State-machine thinking (agent loops with step budgets and termination)
- Graph basics: nodes/edges/adjacency, BFS-style traversal
- Tool schemas as JSON; validating model-emitted calls before execution
- Tenant context propagation (every layer carries tenant ID; default deny)
- Structured logging/metrics naming; reading a trace end-to-end

## 3. Code examples (reading examples)

Tiny knowledge-graph adjacency + neighborhood lookup (illustrative):

```python
graph = {
    "ASP.NET Core": {"authentication", "middleware"},
    "authentication": {"JWT", "cookies"},
}

def neighbours(entity: str) -> set[str]:
    return graph.get(entity, set())
```

Tool-call schema shape (illustrative JSON the model must fill):

```json
{"name": "search_documents", "arguments": {"query": "jwt validation", "top_k": 5}}
```

Tenant filter discipline (conceptual snippet):

```python
# Every retrieved chunk must satisfy BOTH relevance and access:
results = [r for r in results if r.tenant_id == request_tenant_id]
```

## 4. Common pitfalls

- Agent loops without step/cost budgets; tools with ambient authority.
- Graph extraction errors silently becoming “facts.”
- Tenant ID taken from client payload instead of authenticated identity.
- Scaling ingestion before measuring where time actually goes.
- Dashboards nobody alerts on.

## 5. Evidence required to mark mastered

- [ ] Week 14: agentic prototype with bounded steps + logged tool calls
- [ ] Week 15: graph prototype compared against vector baseline
- [ ] Week 16: one adaptive/corrective strategy measured on labeled questions
- [ ] Week 17: cross-tenant leakage tests pass
- [ ] Weeks 18–19: distributed design + observability with measured latency/cost
- [ ] Week 20: capstone accepted against its criteria

## Related

`production.md` · `retrieval.md` · `week-14/` … `week-20/` · `projects/enterprise-rag/`
