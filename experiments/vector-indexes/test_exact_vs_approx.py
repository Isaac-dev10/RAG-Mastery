"""Tests for exact_top_k in exact_vs_approx.py (loaded by path: folder name has a hyphen)."""

import importlib.util
from pathlib import Path

import numpy as np
import pytest

_spec = importlib.util.spec_from_file_location(
    "exact_vs_approx", Path(__file__).parent / "exact_vs_approx.py"
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
exact_top_k = _mod.exact_top_k


def test_best_first_order_toy() -> None:
    matrix = np.array([[1.0, 0.0], [0.0, 1.0], [0.7, 0.7]], dtype=np.float32)
    query = np.array([1.0, 0.0], dtype=np.float32)
    result = exact_top_k(matrix, query, k=2)
    assert list(result) == [0, 2]


def test_matches_brute_force() -> None:
    rng = np.random.default_rng(7)
    matrix = rng.standard_normal((500, 32)).astype(np.float32)
    matrix /= np.linalg.norm(matrix, axis=1, keepdims=True)
    query = rng.standard_normal(32).astype(np.float32)
    query = (query / np.linalg.norm(query)).astype(np.float32)
    scores = matrix @ query
    expected = np.argsort(scores)[::-1][:10]
    assert np.array_equal(exact_top_k(matrix, query, k=10), expected)


def test_k_zero_raises() -> None:
    with pytest.raises(ValueError):
        exact_top_k(np.ones((3, 2), dtype=np.float32), np.ones(2, dtype=np.float32), k=0)


def test_k_exceeds_rows_raises() -> None:
    with pytest.raises(ValueError):
        exact_top_k(np.ones((3, 2), dtype=np.float32), np.ones(2, dtype=np.float32), k=4)


def test_dimension_mismatch_raises() -> None:
    with pytest.raises(ValueError):
        exact_top_k(np.ones((3, 2), dtype=np.float32), np.ones(5, dtype=np.float32), k=1)


def test_query_must_be_1d() -> None:
    with pytest.raises(ValueError):
        exact_top_k(np.ones((3, 2), dtype=np.float32), np.ones((1, 2), dtype=np.float32), k=1)


def test_matrix_must_be_2d() -> None:
    with pytest.raises(ValueError):
        exact_top_k(np.ones(2, dtype=np.float32), np.ones(2, dtype=np.float32), k=1)
