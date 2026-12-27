import numpy as np
import pytest

from embeddings.similarity import (
    cosine_similarity,
    dot_product_similarity,
    euclidean_distance
)


# -------------------------
# Dot Product Tests
# -------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([1, 0, 0], [0, 1, 0], 0),
        ([1, 2, 3], [4, 5, 6], 32),
        ([1, 1, 1], [1, 1, 1], 3),
        ([0, 0, 0], [1, 2, 3], 0),
    ]
)
def test_dot_product_similarity(a, b, expected):
    result = dot_product_similarity(
        np.array(a),
        np.array(b)
    )

    assert np.isclose(result, expected)


# -------------------------
# Cosine Similarity Tests
# -------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([1, 0, 0], [1, 0, 0], 1.0),
        ([1, 0, 0], [0, 1, 0], 0.0),
        ([1, 0, 0], [-1, 0, 0], -1.0),
        ([0, 0, 0], [1, 0, 0], 0.0),
    ]
)
def test_cosine_similarity(a, b, expected):
    result = cosine_similarity(
        np.array(a),
        np.array(b)
    )

    assert np.isclose(result, expected)


# -------------------------
# Euclidean Distance Tests
# -------------------------

@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([1, 0, 0], [0, 1, 0], np.sqrt(2)),
        ([1, 2, 3], [1, 2, 3], 0.0),
        ([1, 2], [4, 6], 5.0),
        ([0, 0, 0], [1, 2, 3], np.sqrt(14)),
    ]
)
def test_euclidean_distance(a, b, expected):
    result = euclidean_distance(
        np.array(a),
        np.array(b)
    )

    assert np.isclose(result, expected)