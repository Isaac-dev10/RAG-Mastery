# References

From `docs/RAG_Engineering_Learning_Plan.md` §9 (official documentation
first) and the technology stack in §4. Add entries as they are used;
note the week they were used in.

## Official documentation / courses

| Resource | Purpose | Used in week |
| --- | --- | --- |
| [Hugging Face NLP Course](https://huggingface.co/learn/nlp-course) | NLP and transformer foundations | |
| [Sentence Transformers](https://www.sbert.net/) | Embeddings, semantic search, and reranking | |
| [Qdrant documentation](https://qdrant.tech/documentation/) | Vector database concepts and implementation | |
| [pgvector](https://github.com/pgvector/pgvector) | Vector search in PostgreSQL | |
| [Ragas](https://docs.ragas.io/) | RAG evaluation | |
| [DeepEval](https://deepeval.com/) | LLM application testing | |
| [Langfuse](https://langfuse.com/docs) | Observability | |
| [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | Agentic workflows | |
| [FastAPI](https://fastapi.tiangolo.com/) | Python API development | |
| [ASP.NET Core](https://learn.microsoft.com/aspnet/core/) | .NET application integration | |

## Technology stack (plan §4)

- **Languages/frameworks:** Python, C# / ASP.NET Core, Next.js (optional UI), FastAPI
- **Models and AI libraries:** Sentence Transformers, Hugging Face Transformers, PyTorch, FastEmbed, Ollama (local experimentation)
- **Storage and infrastructure:** PostgreSQL, pgvector, Qdrant, Redis, RabbitMQ, MinIO or another S3-compatible object store, Docker
- **Frameworks introduced after fundamentals:** LangChain, LlamaIndex, LangGraph
- **Evaluation and observability:** Ragas, DeepEval, Langfuse, OpenTelemetry

Rule of thumb from the plan: free/open-source and local models by default; introduce paid APIs only when a specific experiment requires them.
