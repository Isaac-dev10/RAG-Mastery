import json
from pathlib import Path
import numpy as np
from embeddings.model import EmbeddingGenerator
from embeddings.similarity import dot_product_similarity, cosine_similarity, euclidean_distance

def load_documents(file_path: str) -> list[dict]:
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        documents: list[dict] = json.load(file)

    return documents


def generate_document_embeddings(
    documents: list[dict],
    generator: EmbeddingGenerator
) -> np.ndarray:

    contents = [doc["content"] for doc in documents]

    return generator.generate(contents)

def retrieve_documents(
    query: str,
    documents: list[dict],
    document_embeddings: np.ndarray,
    generator: EmbeddingGenerator,
    top_k: int = 3
) -> list[dict]:
    query_embedding = generator.generate([query])
    # similarities = np.dot(document_embeddings, query_embedding.T).flatten()
    similarities = np.array([cosine_similarity(doc_emb, query_embedding[0]) for doc_emb in document_embeddings])
    similarities_indices = np.argsort(similarities)[::-1][:top_k]
    return [
    {
        "document": documents[i],
        "score": float(similarities[i])
    }
    for i in similarities_indices
]
    
        # TODO:
    # 1. Generate an embedding for the query.
    # 2. Calculate similarity against document embeddings.
    # 3. Find the top_k highest scores.
    # 4. Return the matching documents with their scores.


def print_retrieval_results(query: str, results: list[dict]) -> None:
    print("_" * 50)
    print(f"Query: {query}")
    print(f"Top {len(results)} results:")

    for result in results:
        print(f"Score: {result['score']:.4f}")
        print(f"Title: {result['document']['title']}")
        print(f"Content: {result['document']['content']}")
        print("-" * 50)


if __name__ == "__main__":
    generator = EmbeddingGenerator()

    documents = load_documents("data/documents.json")

    document_embeddings = generate_document_embeddings(
        documents=documents,
        generator=generator
    )
    querries = [
        "What is RAG?",
        "How does retrieval augmented generation work?",
        "What is the relationship between LLMs and external documents?"
    ]
    for query in querries:
        selected_query = query
        print(f"Selected query: {selected_query}")
        results = retrieve_documents(
            query=selected_query,
            documents=documents,
            document_embeddings=document_embeddings,
            generator=generator
        )


        print_retrieval_results(
            query=selected_query,
            results=results
        )