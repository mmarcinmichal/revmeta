"""Pure recoverability metric and scored-method identities; no retrieval engines."""

from fractions import Fraction

METHODS = (
    ("bm25", "BM25"),
    ("dense-primary", "Embeddings"),
    ("dense-sensitivity", "Embeddings (sensitivity)"),
)


def expected_random_ap(n: int, r: int) -> float | None:
    """Exact uniform-ranking AP expectation, evaluated with rational arithmetic."""
    if not 0 <= r <= n:
        raise ValueError("Positive count must be between zero and judged count")
    if not r:
        return None
    if r == n:
        return 1.0
    harmonic = sum((Fraction(1, i) for i in range(1, n + 1)), Fraction())
    return float((Fraction(r - 1, n - 1) * (n - harmonic) + harmonic) / n)
