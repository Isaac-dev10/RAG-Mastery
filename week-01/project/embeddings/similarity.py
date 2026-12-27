import numpy as np

def dot_product_similarity(vector_a: np.ndarray, vector_b: np.ndarray) -> float:
    """
    Calculate the dot product similarity between two vectors.

    Args:
        vector_a (np.ndarray): First vector.
        vector_b (np.ndarray): Second vector.

    Returns:
        float: Dot product similarity score.
    """
    return np.dot(vector_a, vector_b)
def cosine_similarity(
    vector_a: np.ndarray,
    vector_b: np.ndarray
) -> float:
    """
    Calculate the cosine similarity between two vectors.

    Args:
        vector_a (np.ndarray): First vector.
        vector_b (np.ndarray): Second vector.

    Returns:
        float: Cosine similarity score between -1 and 1.
    """
    dot_product = np.dot(vector_a, vector_b)
    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    return (
        0.0
        if norm_a == 0 or norm_b == 0
        else dot_product / (norm_a * norm_b)
    )

def euclidean_distance(vector_a: np.ndarray, vector_b: np.ndarray) -> float:
    """
    Calculate the Euclidean distance between two vectors.

    Args:
        vector_a (np.ndarray): First vector.
        vector_b (np.ndarray): Second vector.

    Returns:
        float: Euclidean distance.
    """
    return np.linalg.norm(vector_a - vector_b)