# Concepts

Running glossary, keyed to the week where each concept is learned in
`docs/RAG_Engineering_Learning_Plan.md`. Add or refine entries as concepts click.

## Week 1 — Embeddings and similarity

- **Embedding** — a numeric vector representing text meaning; semantically similar texts get similar vectors.
- **Vector space** — the high-dimensional space embedding vectors live in; dimensions are learned features, not human-readable labels.
- **Tokenization** — splitting text into tokens (subword units) and mapping them to token IDs via a model's vocabulary.
- **Pooling** — combining token-level hidden states into one sentence vector.
- **Normalization** — scaling a vector to unit length so similarity measures compare direction, not magnitude.
- **Cosine similarity** — angle between vectors: `(A · B) / (||A|| · ||B||)`; 1 = same direction, 0 = unrelated, -1 = opposite.
- **Dot product** — `sum(a[i] * b[i])`; on normalized vectors it ranks identically to cosine similarity.
- **Euclidean distance** — straight-line distance `sqrt(sum((a[i] - b[i])^2))`; smallest = most similar.
- **Semantic vs keyword similarity** — embeddings capture meaning, so differently-worded texts can rank high while keyword overlap cannot explain it.

## Week 2 — Models and indexes

- **Exact nearest neighbor** — compares the query against every vector; correct but slow at scale.
- **Approximate nearest neighbor (ANN)** — index structures that trade a little accuracy for large speed/memory wins.

## Week 3 — Documents and chunking

- **Chunking** — splitting documents into retrieval-sized pieces; size/overlap/structure change what can be found.
- **Metadata** — stored facts about a chunk (source, page/section location, category, tenant, permissions) used for filtering and citations.
- **Ingestion** — the pipeline: parse → clean/normalize → chunk → embed → store with metadata.

## Week 4 — Generation

- **Retrieval pipeline** — query → embed/search → top-k chunks → prompt → generated answer.
- **Grounding** — the answer must be supported by retrieved text; unsupported claims are hallucinations.
- **Citation** — pointing the answer back to the source chunk(s) it came from.
- **Uncertainty response** — explicitly saying evidence is insufficient instead of inventing an answer.

## Weeks 5–7 — Advanced retrieval

- **Sparse retrieval / BM25** — keyword scoring based on term frequency and rarity; strong on exact terms and IDs.
- **Dense retrieval** — embedding-based semantic search.
- **Hybrid search** — combining sparse and dense results.
- **Reciprocal rank fusion (RRF)** — merging multiple ranked lists using each result's rank in each list.
- **Reranking** — a second, typically more accurate model re-orders the first-pass results; better precision, more cost/latency.
- **Query rewriting / multi-query** — reformulating or expanding the user query (possibly several variants) before retrieval.
- **Parent-child retrieval** — retrieve small precise chunks, return their larger parent context to the prompt.
- **Contextual retrieval** — enriching chunks (and/or queries) with surrounding context so they embed and match better.

## Weeks 8–10 — Evaluation

- **Ground truth / relevance labels** — human-marked query→relevant-document judgments that make measurement possible.
- **Precision@K** — relevant retrieved documents / K.
- **Recall@K** — relevant retrieved documents / all relevant documents.
- **MRR** — mean reciprocal rank: rewards putting a relevant result as early as possible.
- **NDCG** — rank-aware metric that also weights how relevant each result is.
- **Faithfulness** — whether every claim in the answer is supported by the retrieved context.
- **Answer relevance** — whether the answer actually addresses the question asked.
- **Error analysis** — inspecting which queries fail and why, instead of trusting a single aggregate score.

## Weeks 11–13 — Production service

- **Streaming** — returning generated tokens incrementally instead of waiting for the full answer.
- **Asynchronous ingestion** — upload returns immediately; parsing/embedding happens in background workers via a queue.
- **Document-level permissions** — retrieval must only return chunks the requesting user/tenant is allowed to see.
- **Prompt injection** — malicious instructions in documents or queries trying to override the system prompt or leak data; a security boundary, not a prompt wording problem.

## Weeks 14–20 — Enterprise

- **Tool calling / agent** — the model plans steps and calls external tools (including retrieval) instead of answering in one pass.
- **Knowledge graph / Graph RAG** — entities and relations extracted from documents, retrieved as a graph/subgraph for multi-hop questions.
- **Multi-hop / adaptive / corrective RAG** — strategies that retrieve iteratively, choose the strategy per question, or detect and repair bad retrieval.
- **Multimodal RAG** — retrieval/generation over text plus images or other modalities.
- **Multi-tenancy / tenant isolation** — separating each organization's data, indexes, and access so tenants can never see each other's documents.
- **Observability** — structured logs, traces, and metrics (e.g. OpenTelemetry) showing latency, cost, and failures per request.
