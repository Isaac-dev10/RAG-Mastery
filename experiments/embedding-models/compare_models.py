"""Week 2 Day 1: compare two embedding models on identical data.

Loads week-01/project/data/documents.json, embeds the documents and three
fixed queries with each model, and prints the top-3 ranking per query.
Scores are NOT comparable across models (different vector spaces);
rankings are.

Run from the repo root with the project venv activated:
    python experiments/embedding-models/compare_models.py
"""

import sys
import time
from pathlib import Path

import numpy as np

PROJECT_DIR = Path(__file__).resolve().parents[2] / "week-01" / "project"
sys.path.insert(0, str(PROJECT_DIR))

from embeddings.model import EmbeddingGenerator  # noqa: E402
from retrieval.search import generate_document_embeddings, load_documents  # noqa: E402

DOCUMENTS_PATH = PROJECT_DIR / "data" / "documents.json"
QUERIES = [
    "What is RAG?",
    "How does retrieval augmented generation work?",
    "What is the relationship between LLMs and external documents?",
]
MODELS = [
    "sentence-transformers/all-MiniLM-L6-v2",
    "sentence-transformers/all-mpnet-base-v2",
]
TOP_K = 3


def run_model(model_name: str, documents: list[dict]) -> None:
    generator = EmbeddingGenerator(model_name=model_name)

    start = time.perf_counter()
    document_embeddings = generate_document_embeddings(documents, generator)
    elapsed = time.perf_counter() - start

    norms = np.linalg.norm(document_embeddings, axis=1)
    print(f"\n{'=' * 60}")
    print(f"Model: {model_name}")
    print(f"Embedding shape: {document_embeddings.shape}")
    print(f"Doc embedding time: {elapsed:.2f}s for {len(documents)} documents")
    print(f"Norm min/max: {norms.min():.6f} / {norms.max():.6f}")

    for query in QUERIES:
        query_embedding = generator.generate([query])
        similarities = np.dot(document_embeddings, query_embedding.T).flatten()
        top_indices = np.argsort(similarities)[::-1][:TOP_K]

        print(f"\nQuery: {query}")
        for rank, idx in enumerate(top_indices, start=1):
            print(f"  {rank}. {float(similarities[idx]):.4f}  {documents[idx]['title']}")


def main() -> None:
    documents = load_documents(str(DOCUMENTS_PATH))
    print(f"Documents: {len(documents)} from {DOCUMENTS_PATH}")
    for model_name in MODELS:
        run_model(model_name, documents)


if __name__ == "__main__":
    main()
