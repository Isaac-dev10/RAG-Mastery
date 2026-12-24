# RAG Engineering Learning Plan

**Duration:** 20 weeks\
**Study commitment:** 20 hours per week (approximately 400 hours total)\
**Languages:** Python for AI/RAG engineering; C# and ASP.NET Core for
enterprise integration\
**Starting level:** Has built basic RAG applications\
**Budget:** Free and open-source first

## 1. Learning goals

By the end of this program, you should be able to:

1.  Explain embedding models, vector representations, and retrieval
    algorithms.
2.  Build RAG pipelines without depending on high-level frameworks.
3.  Design and improve advanced retrieval systems.
4.  Evaluate retrieval and generation quality with measurable metrics.
5.  Implement hybrid search, reranking, query rewriting, and context
    optimization.
6.  Build agentic, graph-based, and multimodal RAG prototypes.
7.  Integrate Python AI services with ASP.NET Core.
8.  Design secure, observable, multi-tenant RAG systems.
9.  Deploy, monitor, and optimize enterprise RAG applications.

## 2. Weekly time allocation

Use this allocation as a default. Adjust it when a project needs more
implementation time.

  Activity                                Hours per week
  ------------------------------------- ----------------
  Concepts and theory                                  4
  Official documentation and research                  2
  Hands-on exercises                                   5
  Project development                                  6
  Testing and evaluation                               2
  Notes and review                                     1
  **Total**                                       **20**

A five-day schedule of four hours per day is a practical starting point.
Keep a flexible buffer for unfinished work.

## 3. Twenty-week curriculum

  -----------------------------------------------------------------------
  Week                    Topics                  Practical outcome
  ----------------------- ----------------------- -----------------------
  1                       Embeddings,             Semantic search engine
                          tokenization, vector    
                          mathematics, similarity 

  2                       Embedding models,       Vector search benchmark
                          vector indexes, exact   
                          and approximate         
                          nearest-neighbor search 

  3                       Document parsing,       Document processing
                          cleaning, chunking,     pipeline
                          metadata, ingestion     

  4                       Retrieval pipeline,     Custom RAG engine
                          prompt construction,    
                          grounding, citations    

  5                       BM25, sparse and dense  Hybrid search prototype
                          retrieval, hybrid       
                          search                  

  6                       Reranking, reciprocal   Retrieval optimizer
                          rank fusion, query      
                          rewriting               

  7                       Multi-query retrieval,  Advanced RAG pipeline
                          parent-child retrieval, 
                          contextual retrieval    

  8                       Evaluation datasets,    RAG evaluation dataset
                          relevance labels,       
                          ground truth            

  9                       Precision, recall, MRR, Evaluation framework
                          NDCG, faithfulness,     
                          answer relevance        

  10                      Experiments, error      RAG benchmark report
                          analysis, retrieval and 
                          generation optimization 

  11                      FastAPI, ASP.NET Core   RAG service API
                          integration, streaming  

  12                      Queues, background      Async ingestion
                          workers, caching,       pipeline
                          asynchronous ingestion  

  13                      Authentication,         Secure RAG backend
                          authorization, document 
                          permissions,            
                          prompt-injection        
                          defense                 

  14                      Tool calling, agents,   Agentic RAG prototype
                          planning, LangGraph     

  15                      Knowledge graphs,       Graph RAG prototype
                          entity extraction,      
                          graph retrieval         

  16                      Multi-hop, adaptive,    Advanced RAG
                          corrective, and         application
                          multimodal RAG          

  17                      Multi-tenancy, tenant   Tenant-aware RAG
                          isolation,              
                          document-level access   
                          control                 

  18                      Distributed             Distributed ingestion
                          architecture, scaling,  design
                          storage, ingestion      
                          throughput              

  19                      Observability,          Monitoring and
                          reliability, cost and   operations
                          latency optimization    

  20                      Integration,            Enterprise RAG capstone
                          deployment, testing,    
                          documentation           
  -----------------------------------------------------------------------

## 4. Recommended technology stack

### Languages and application frameworks

-   **Python:** Primary language for embeddings, retrieval,
    experimentation, evaluation, and AI services.
-   **C# / ASP.NET Core:** Application APIs, identity, authorization,
    business logic, orchestration, and enterprise integration.
-   **Next.js:** Optional frontend for the knowledge platform.
-   **FastAPI:** Python service layer.

### Models and AI libraries

-   Sentence Transformers
-   Hugging Face Transformers
-   PyTorch
-   FastEmbed
-   Ollama for local model experimentation

### Storage and infrastructure

-   PostgreSQL
-   pgvector
-   Qdrant
-   Redis
-   RabbitMQ
-   MinIO or another S3-compatible object store
-   Docker

### Frameworks to introduce after understanding the fundamentals

-   LangChain
-   LlamaIndex
-   LangGraph

### Evaluation and observability

-   Ragas
-   DeepEval
-   Langfuse
-   OpenTelemetry

**Learning principle:** Implement the core concepts yourself before
relying on frameworks. Use local and open-source tools by default.
Introduce paid APIs only when a specific experiment requires them.

## 5. Recommended application architecture

Use clear boundaries between the AI service and the enterprise
application.

``` text
                         Next.js UI
                             |
                      ASP.NET Core API
                             |
                 Identity and Authorization
                             |
                    Application Layer
                             |
                  RAG Orchestration Layer
                       /           \
                Python RAG API    Business Data
                    |
          -------------------------
          |           |           |
       Retrieval   Embedding   Generation
          |           |           |
        Qdrant     Local Model   Local LLM
          |
      PostgreSQL metadata

Document ingestion:
Upload -> Object Storage -> Message Queue -> Worker
       -> Parse -> Chunk -> Embed -> Vector Database
```

Suggested responsibility split:

-   **Python:** AI processing, embeddings, retrieval, reranking,
    evaluation.
-   **ASP.NET Core:** Identity, authorization, business logic,
    application orchestration, public APIs.
-   **PostgreSQL:** Application data, document metadata, tenant
    information.
-   **Qdrant or pgvector:** Vector storage and retrieval.
-   **RabbitMQ:** Asynchronous ingestion jobs.
-   **Next.js:** User interface.

## 6. Major projects

Build one evolving codebase where possible. Each project should reuse
and improve previous work.

### Project 1 --- Semantic Search Engine (Weeks 1--2)

**Goal:** Understand retrieval without an LLM.

Features: - Load a collection of text records. - Generate embeddings. -
Store vectors locally, then experiment with a vector database. - Embed
user queries. - Retrieve top-K results. - Display metadata and
similarity scores. - Compare embedding models and retrieval
approaches. - Create a small relevance-labeled evaluation set.

Deliverable: A working semantic retrieval engine and benchmark report.

### Project 2 --- Custom RAG Engine (Weeks 3--4)

**Goal:** Build the RAG pipeline from first principles.

Features: - Parse PDF, DOCX, HTML, and text files. - Clean and normalize
extracted text. - Implement and compare chunking strategies. - Attach
metadata and source locations. - Generate and store embeddings. -
Retrieve relevant chunks. - Construct grounded prompts. - Generate
answers with source citations. - Return an explicit uncertainty response
when evidence is insufficient.

Deliverable: A reusable RAG pipeline without relying on a high-level RAG
framework.

### Project 3 --- Advanced RAG Platform (Weeks 5--10)

**Goal:** Improve retrieval quality and measure the effect of changes.

Features: - BM25 and dense retrieval. - Hybrid search. - Reranking. -
Reciprocal Rank Fusion. - Query rewriting and multi-query retrieval. -
Metadata filtering. - Parent-child retrieval. - Context compression. -
Evaluation datasets and metrics. - Experiment tracking and error
analysis.

Deliverable: A configurable retrieval platform with reproducible
benchmark results.

### Project 4 --- Production RAG Service (Weeks 11--13)

**Goal:** Build a production-oriented backend.

Features: - FastAPI RAG service. - ASP.NET Core integration. - Streaming
responses. - Asynchronous document ingestion. - Background workers and
queues. - Authentication and authorization. - Document-level access
control. - Caching, retries, and rate limits. - Structured logging and
tracing. - Security tests, including prompt-injection and data-access
tests.

Deliverable: A secure RAG backend that can be consumed by a separate
application.

### Project 5 --- Enterprise Knowledge Platform (Weeks 14--20)

**Goal:** Design and implement an enterprise-ready knowledge platform.

Features: - Agentic retrieval and tool calling. - Graph-based retrieval
prototype. - Multi-hop and adaptive retrieval. - Multi-tenant
organizations. - Tenant and document-level isolation. - Distributed
ingestion. - Document versioning and lifecycle management. -
Observability and operational dashboards. - Latency, throughput, and
cost optimization. - Reliability, deployment, and end-to-end testing.

Deliverable: An integrated enterprise RAG platform with architecture
documentation, security controls, evaluation results, and operational
guidance.

## 7. Week 1 detailed study plan

**Theme:** Embedding fundamentals and a semantic search engine.

By the end of Week 1, you should be able to explain and implement: - How
embedding models transform text into vectors. - Why semantic similarity
differs from keyword overlap. - Cosine similarity, dot product, and
Euclidean distance. - The effect of vector normalization. - Basic
retrieval evaluation. - A Python retrieval service consumed by a C#
client.

### Day 1 --- Embedding fundamentals (4 hours)

Study: 1. What is a vector? 2. What is a high-dimensional vector space?
3. Word embeddings versus sentence embeddings. 4. How embedding models
learn semantic representations. 5. Embedding dimensions. 6. Semantic
similarity and its limitations.

Exercises: - Create 20 sentences covering programming, databases,
authentication, networking, and AI. - Predict which sentences should be
semantically similar. - Identify sentences that share keywords but have
different meanings. - Write a short explanation of embeddings in your
own words.

Deliverable: A concise technical note explaining embeddings and semantic
search.

### Day 2 --- Embedding models and tokenization (4 hours)

Study: - Tokenization, token IDs, and vocabulary. - Transformer encoders
and attention at a conceptual level. - Hidden states and pooling. -
Sentence embeddings and normalization. - Embedding inference and model
limitations.

Install a local Python environment:

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install sentence-transformers numpy pandas matplotlib
```

Start with `sentence-transformers/all-MiniLM-L6-v2`, a compact model
that produces 384-dimensional embeddings.

Example:

``` python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

sentences = [
    "How do I reset my password?",
    "I forgot my login credentials.",
    "How do I optimize SQL queries?",
]

embeddings = model.encode(
    sentences,
    normalize_embeddings=True,
)

print(embeddings.shape)
```

Exercises: 1. Generate embeddings for 100 sentences. 2. Print and
inspect vector dimensions. 3. Compare similar and unrelated sentences.
4. Compare normalized and unnormalized vectors. 5. Experiment with
changes in sentence wording.

Deliverable: A reusable Python embedding generator.

### Day 3 --- Vector mathematics and similarity (4 hours)

Study:

**Dot product**

``` text
A · B = sum(a[i] * b[i])
```

**Cosine similarity**

``` text
cos(A, B) = (A · B) / (||A|| * ||B||)
```

**Euclidean distance**

``` text
distance(A, B) = sqrt(sum((a[i] - b[i])^2))
```

Implement the functions yourself:

``` python
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

def euclidean_distance(a, b):
    return np.linalg.norm(a - b)

def dot_product(a, b):
    return np.dot(a, b)
```

Exercises: - Compare all three measures. - Test identical, orthogonal,
and opposite vectors. - Compare normalized and unnormalized vectors. -
Explain when dot product and cosine similarity produce equivalent
rankings.

Deliverable: A small vector similarity library with unit tests.

### Day 4 --- Build the semantic search engine (4 hours)

Build a local application that: 1. Loads documents from JSON. 2.
Generates document embeddings. 3. Stores vectors locally. 4. Accepts a
search query. 5. Generates a query embedding. 6. Calculates similarity
scores. 7. Returns the top five results. 8. Displays document metadata
and scores.

Create at least 500 records about: - Programming. - ASP.NET Core. -
Next.js. - SQL Server. - Software architecture. - Authentication. -
Artificial intelligence.

Example document:

``` json
{
  "id": "doc-001",
  "title": "Authentication in ASP.NET Core",
  "content": "ASP.NET Core supports authentication...",
  "category": "dotnet",
  "source": "documentation"
}
```

Use NumPy for exact vector search. Do not introduce Qdrant, LangChain,
or LlamaIndex yet.

Suggested structure:

``` text
week-01/
├── data/
│   └── documents.json
├── embeddings/
│   ├── model.py
│   └── similarity.py
├── retrieval/
│   └── search.py
├── evaluation/
│   └── metrics.py
├── api/
│   └── main.py
├── tests/
└── README.md
```

Optional: Expose a FastAPI endpoint:

`POST /search`

Request:

``` json
{
  "query": "How can I secure an API?",
  "top_k": 5
}
```

Deliverable: A working semantic search engine.

### Day 5 --- Evaluation and C# integration (4 hours)

**Part A: Retrieval evaluation**

Create 20 test queries. Manually identify relevant document IDs for each
query.

Implement: - Precision@K - Recall@K - Mean Reciprocal Rank (MRR)

Definitions:

``` text
Precision@K =
  relevant retrieved documents / K

Recall@K =
  relevant retrieved documents / all relevant documents
```

Use the results to establish a baseline. Do not invent or assume
benchmark scores.

**Part B: C# integration**

Create a .NET console application that calls your Python API.

``` csharp
using System.Net.Http.Json;

using var client = new HttpClient();

var response = await client.PostAsJsonAsync(
    "http://localhost:8000/search",
    new
    {
        query = "How do I secure an API?",
        top_k = 5
    }
);

response.EnsureSuccessStatusCode();

var result = await response.Content.ReadAsStringAsync();

Console.WriteLine(result);
```

Deliverables: - Python embedding generator. - Vector similarity
implementation. - Local semantic search engine. - FastAPI search
endpoint. - C# console client. - 20-query evaluation dataset. -
Precision@K, Recall@K, and MRR calculations. - README explaining the
architecture.

## 8. Week 1 acceptance checklist

-   [ ] Explain embeddings and vector spaces in your own words.
-   [ ] Generate embeddings locally.
-   [ ] Explain tokenization, pooling, and normalization.
-   [ ] Implement cosine similarity.
-   [ ] Implement dot product and Euclidean distance.
-   [ ] Write unit tests for similarity functions.
-   [ ] Build a top-K semantic search engine.
-   [ ] Create a dataset of at least 500 records.
-   [ ] Expose a FastAPI search endpoint.
-   [ ] Call the endpoint from C#.
-   [ ] Create 20 labeled evaluation queries.
-   [ ] Calculate Precision@K, Recall@K, and MRR.
-   [ ] Document limitations and experiment results.

## 9. Learning resources

Use official documentation as your primary technical reference.

  -----------------------------------------------------------------------------------------------------------
  Resource                                                                Purpose
  ----------------------------------------------------------------------- -----------------------------------
  [Hugging Face NLP Course](https://huggingface.co/learn/nlp-course)      NLP and transformer foundations

  [Sentence Transformers](https://www.sbert.net/)                         Embeddings, semantic search, and
                                                                          reranking

  [Qdrant documentation](https://qdrant.tech/documentation/)              Vector database concepts and
                                                                          implementation

  [pgvector](https://github.com/pgvector/pgvector)                        Vector search in PostgreSQL

  [Ragas](https://docs.ragas.io/)                                         RAG evaluation

  [DeepEval](https://deepeval.com/)                                       LLM application testing

  [Langfuse](https://langfuse.com/docs)                                   Observability

  [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)   Agentic workflows

  [FastAPI](https://fastapi.tiangolo.com/)                                Python API development

  [ASP.NET Core](https://learn.microsoft.com/aspnet/core/)                .NET application integration
  -----------------------------------------------------------------------------------------------------------

## 10. Working with coding agents

Use OpenCode, Claude Code, Codex, Cursor, or another coding agent as an
instructor and reviewer, not as a replacement for your own
implementation.

Recommended repository structure:

``` text
RAG-Mastery/
├── AGENTS.md
├── docs/
│   ├── roadmap.md
│   ├── learning-progress.md
│   └── concepts.md
├── week-01/
├── week-02/
├── projects/
│   ├── semantic-search/
│   ├── custom-rag/
│   ├── advanced-rag/
│   ├── production-rag/
│   └── enterprise-rag/
├── experiments/
│   ├── embedding-models/
│   ├── chunking/
│   └── retrieval/
└── resources/
    └── references.md
```

### Agent teaching rules

1.  Explain concepts before implementation.
2.  Teach one concept at a time.
3.  Give exercises before revealing solutions.
4.  Ask questions to verify understanding.
5.  Explain why a technology or algorithm is needed.
6.  Prefer official documentation and open-source tools.
7.  Do not introduce frameworks before explaining the underlying
    concepts.
8.  Never claim code works without testing it.
9.  Do not fabricate benchmark results.
10. Do not modify unrelated files.
11. Review the learner's implementation before proposing replacements.
12. Update progress only when there is evidence of completed work.

### Daily learning workflow

1.  **Learn:** Study one concept.
2.  **Understand:** Explain it back in your own words.
3.  **Practice:** Complete a small exercise.
4.  **Implement:** Write the code yourself.
5.  **Review:** Ask the coding agent to inspect the implementation.
6.  **Evaluate:** Complete a knowledge check.
7.  **Record:** Update notes and commit work to Git.

Suggested reusable commands: - `/learn` --- start or continue the next
lesson. - `/review` --- review implementation and tests. - `/assess` ---
run a knowledge and project assessment.

## 11. Progress tracking

Maintain `docs/learning-progress.md` with:

``` markdown
# Learning Progress

## Current status
- Current week: 1
- Current day: 1
- Completed hours: 0 / 20

## Completed lessons
- [ ] Day 1 — Embedding fundamentals
- [ ] Day 2 — Embedding models and tokenization
- [ ] Day 3 — Vector mathematics and similarity
- [ ] Day 4 — Semantic search engine
- [ ] Day 5 — Evaluation and C# integration

## Knowledge gaps
- To be updated after assessments.

## Project status
- Not started.

## Next action
- Study embedding fundamentals.
```

At the end of every week: - Review completed objectives. - Inspect the
code and tests. - Record actual evaluation results. - Document knowledge
gaps. - Update the learning progress file. - Decide whether you are
ready for the next week.

## 12. Core principles

1.  **Don't hide behind frameworks.** Understand the underlying
    algorithms before relying on LangChain or LlamaIndex.
2.  **Measure everything.** When changing a chunking strategy, embedding
    model, or retrieval algorithm, measure whether it improves results.
3.  **Think like a software architect.** Treat ingestion, retrieval,
    generation, evaluation, security, and monitoring as distinct
    engineering components.
4.  **Build incrementally.** Prefer one evolving codebase over
    disconnected tutorials.
5.  **Learn to explain your decisions.** You should be able to defend
    your architecture, model, database, and retrieval choices.
6.  **Use agents deliberately.** Let them teach, challenge, review, and
    test you, but do not outsource the learning.

------------------------------------------------------------------------

## First milestone

Start with **Week 1, Day 1: Embedding Fundamentals**.

Do not move to the next day merely because you have read the material.
Move forward when you can explain the concepts, complete the exercises,
and demonstrate your understanding.
