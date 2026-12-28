# when d =384, N  goes -> 1,000 operations per query = 384,000, memory = 1,536,000 Bytes ~= 1.5 MB
# when d =384, N  goes -> 10,000 operations per query = 3,840,000, memory = 15,360,000 Bytes ~= 15 MB
# when d =384, N  goes -> 100,000 operations per query = 38,400,000, memory = 153,600,000 Bytes ~= 153 MB
import time

import numpy as np

dim = 384
num_queries = 20
sizes = [1000, 10000, 100000]


def exact_top_k(matrix: np.ndarray, query: np.ndarray, k: int = 10) -> np.ndarray:
    """Indices of the k highest dot-product scores, best first.
    Precondition: rows of matrix and query are L2-normalised."""
    if matrix.ndim != 2:
        raise ValueError(f"matrix must be 2-D, got shape {matrix.shape}")
    if query.ndim != 1:
        raise ValueError(f"query must be 1-D, got shape {query.shape}")
    if matrix.shape[1] != query.shape[0]:
        raise ValueError(f"dimension mismatch: matrix has {matrix.shape[1]}, query has {query.shape[0]}")
    if k < 1:
        raise ValueError(f"k must be >= 1, got {k}")
    if k > matrix.shape[0]:
        raise ValueError(f"k ({k}) exceeds number of rows ({matrix.shape[0]})")

    scores = matrix @ query
    candidates = np.argpartition(scores, -k)[-k:]
    order = np.argsort(scores[candidates])[::-1]
    return candidates[order]


def main() -> None:
    query_rng = np.random.default_rng(123)
    queries = query_rng.standard_normal((num_queries, dim)).astype(np.float32)
    queries = queries / np.linalg.norm(queries, axis=1, keepdims=True)

    for size in sizes:
        corpus_rng = np.random.default_rng(0)
        vectors = corpus_rng.standard_normal((size, dim)).astype(np.float32)
        vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
        print(f"size: {size}, shape: {vectors.shape}, dtype: {vectors.dtype}, row0 norm: {np.linalg.norm(vectors[0]):.6f}")
        # Warmup (untimed): first BLAS call per matrix is cold.
        warmup_indices = exact_top_k(vectors, queries[0], k=10)
        print(f"Query 1: Top 10 indices: {warmup_indices}")

        times: list[float] = []
        for query in queries:
            start = time.perf_counter()
            exact_top_k(vectors, query, k=10)
            times.append(time.perf_counter() - start)
        mean_ms = float(np.mean(times) * 1000)
        print(f"size {size}: operations/query = {size * dim:,}, "
              f"memory = {size * dim * 4:,} bytes, mean latency = {mean_ms:.3f} ms/query")


if __name__ == "__main__":
    main()
