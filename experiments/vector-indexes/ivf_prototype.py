import numpy as np
from exact_vs_approx import exact_top_k
# Prediction:
# As nprobe increases from 1 to 50, recall should generally increase
# because more cells are searched. Latency should also increase
# because more candidate vectors must be scored. Eventually,
# recall approaches 100%, but with diminishing improvements.

N = 100_000
D = 384
N_CENTROIDS = 50
N_QUERIES = 20
rng_centroids = np.random.default_rng(0)
centroids = rng_centroids.normal(size=(N_CENTROIDS, D)).astype(np.float32)
centroids /= np.linalg.norm(centroids, axis=1, keepdims=True)
# print (f"centroids shape: {centroids.shape}, dtype: {centroids.dtype}, row0 norm: {np.linalg.norm(centroids[0]):.6f}")
# print (f"centroids: {centroids[:50][:5]}")

def approx_prototype(queries, centroids, cells, nprobe):

    # 1. Calculate query-to-centroid similarities
    query_to_centroid_scores = queries @ centroids.T

    # 2. Select the nearest nprobe centroids for each query
    nprobe_indices = np.argsort(
        query_to_centroid_scores,
        axis=1
    )[:, -nprobe:]

    # 3. Collect candidate indices separately for each query
    all_candidates = []

    for query_centroids in nprobe_indices:

        candidates = np.concatenate([
            cells[i] for i in query_centroids
        ])

        all_candidates.append(candidates)

    return all_candidates


# Generate documents and queries using the same centres
rng = np.random.default_rng(123)

document_centroid_ids = rng.integers(0, N_CENTROIDS, size=N)
query_centroid_ids = rng.integers(0, N_CENTROIDS, size=N_QUERIES)

# matrix 
matrix = centroids[document_centroid_ids] + rng.normal(
    0, 0.05, size=(N, D)
).astype(np.float32)

# queries
queries = centroids[query_centroid_ids] + rng.normal(
    0, 0.05, size=(N_QUERIES, D)
).astype(np.float32)
matrix /= np.linalg.norm(matrix, axis=1, keepdims=True)

queries /= np.linalg.norm(queries, axis=1, keepdims=True)


print("Centroids:", centroids.shape)
print("Documents:", matrix.shape)
print("Queries:", queries.shape)

print("Data type:", matrix.dtype)
print("First document norm:", np.linalg.norm(matrix[0]))
print("First query norm:", np.linalg.norm(queries[0]))

similarities = matrix @ centroids.T
print ("Similarities:", similarities.shape)
cell_ids = np.argmax(similarities,axis=1)

print("Cell IDs:", cell_ids.shape)
print("First 10 cell IDs:", cell_ids[:100])


cells = [
    np.where(cell_ids == i)[0]
    for i in range(N_CENTROIDS)
]
print("Number of cells:", len(cells))
print("Documents in first cell:", len(cells[0]))
print("Total assigned documents:", sum(len(cell) for cell in cells))
print("Largest cell:", max(len(cell) for cell in cells))
print("Smallest cell:", min(len(cell) for cell in cells))

