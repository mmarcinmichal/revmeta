"""Exploratory statistical tests, Holm adjustment and seeded bootstrap intervals."""

from fractions import Fraction

import numpy as np
import pandas as pd
import scipy
from scipy import stats

from .data import AnalysisInputs

SEED = 20261204
RESAMPLES = 10_000


def exact_scores(positions: list[int], judged_count: int) -> tuple[Fraction, Fraction]:
    """Keep the existing one-positive mean and random AP exact until subtraction."""
    mean = sum((Fraction(1, int(p)) for p in positions), Fraction()) / len(positions)
    random = sum((Fraction(1, r) for r in range(1, judged_count + 1)), Fraction()) / judged_count
    return mean, random


def signed_rank(d: np.ndarray, *, alternative: str, zero_method: str, method: str) -> tuple:
    """Apply the existing signed-rank call and record the pinned SciPy auto policy."""
    test = stats.wilcoxon(d, alternative=alternative, zero_method=zero_method, method=method)
    nonzero = d[d != 0]
    ties = len(np.unique(np.abs(nonzero))) < len(nonzero)
    used = "asymptotic" if ties or len(nonzero) != len(d) else "exact"
    return test, used


def bootstrap_mean(d: np.ndarray, *, resamples: int, seed: int) -> np.ndarray:
    """Percentile interval for a mean, resampling the supplied observations."""
    rng = np.random.default_rng(seed)
    sampled = d[rng.integers(0, len(d), size=(resamples, len(d)))].mean(axis=1)
    return np.quantile(sampled, [0.025, 0.975])


def positive_clusters(group: pd.DataFrame, positive_document: dict) -> pd.DataFrame:
    """Group exact term differences by their agreed-positive publication."""
    clusters = {}
    for row in group.itertuples():
        mean, random = exact_scores([row.q1, row.q2, row.q3], int(row.judged_count))
        clusters.setdefault(positive_document[row.term], []).append(mean - random)
    rows = []
    for document in sorted(clusters, key=int):
        values = clusters[document]
        total = sum(values, Fraction())
        rows.append({"positive_document": document, "terms": len(values),
                     "sum_exact": total, "difference": float(total / len(values))})
    return pd.DataFrame(rows)


def bootstrap_clusters(groups: pd.DataFrame, *, resamples: int, seed: int) -> np.ndarray:
    """Resample publications with all their terms; estimate the original term mean."""
    rng = np.random.default_rng(seed)
    selected = rng.integers(0, len(groups), size=(resamples, len(groups)))
    sums = np.array([float(value) for value in groups.sum_exact])
    sizes = groups.terms.to_numpy(dtype=int)
    boot = sums[selected].sum(axis=1) / sizes[selected].sum(axis=1)
    return np.quantile(boot, [0.025, 0.975])


def friedman_sample(matrix: pd.DataFrame) -> object:
    """Apply the existing repeated-measures test to the visible term-by-query matrix."""
    return stats.friedmanchisquare(*matrix.to_numpy().T)


def holm(pvalues: object) -> np.ndarray:
    """Adjust a family of p-values using Holm's step-down procedure."""
    pvalues = np.asarray(pvalues, dtype=float)
    order = np.argsort(pvalues, kind="stable")
    adjusted = np.minimum(
        1,
        np.maximum.accumulate(
            (len(pvalues) - np.arange(len(pvalues))) * pvalues[order]
        ),
    )
    result = np.empty_like(adjusted)
    result[order] = adjusted
    return result


def friedman_test(queries: pd.DataFrame, query_order: tuple[str, ...]) -> pd.DataFrame:
    """Compare query wordings within terms and adjust across models with Holm."""
    friedman = []
    for model, group in queries.groupby("model", sort=True):
        matrix = group.pivot(
            index="term", columns="query", values="reciprocal_rank"
        ).loc[:, list(query_order)]
        test = friedman_sample(matrix)
        friedman.append(
            {
                "model": model,
                "terms": len(matrix),
                "statistic": float(test.statistic),
                "df": matrix.shape[1] - 1,
                "p": float(test.pvalue),
            }
        )
    friedman = pd.DataFrame(friedman)
    friedman["holm_p"] = holm(friedman["p"])
    return friedman


def random_comparison(terms: pd.DataFrame) -> pd.DataFrame:
    """Test term-level AP differences and bootstrap their mean per model."""
    rows = []
    for model, group in terms.groupby("model", sort=True):
        d = group["difference"].to_numpy(dtype=float)
        assert len(d) == 35 and np.isfinite(d).all()
        test, used = signed_rank(
            d, alternative="greater", zero_method="wilcox", method="auto"
        )
        nonzero = d[d != 0]
        lower, upper = bootstrap_mean(d, resamples=RESAMPLES, seed=SEED)
        rows.append(
            {
                "model": model,
                "mean_ap": group["mean_ap"].mean(),
                "random_ap": group["random_ap"].mean(),
                "mean_difference": d.mean(),
                "median_difference": float(np.median(d)),
                "ci_lower": float(lower),
                "ci_upper": float(upper),
                "share_above_random": float((d > 0).mean()),
                "n": len(d),
                "nonzero_n": len(nonzero),
                "statistic": float(test.statistic),
                "method_requested": "auto",
                "method_used": used,
                "scipy_version": scipy.__version__,
                "p": float(test.pvalue),
            }
        )
    result = pd.DataFrame(rows)
    result["holm_p"] = holm(result["p"])
    result["conclusion"] = np.where(
        result["holm_p"] < 0.05, "better than random", "not shown"
    )
    return result


def dependence_check(inputs: AnalysisInputs, terms: pd.DataFrame) -> tuple:
    """Positive-document Wilcoxon; cluster CI targets the original term mean."""
    refs = {c["term"]: c for c in inputs.reference["concepts"] if c["evaluable"]}
    positive_document = {term: c["positive"][0] for term, c in refs.items()}
    counts = {
        "judged_slots": sum(len(c["judged"]) for c in refs.values()),
        "judged_documents": len({d for c in refs.values() for d in c["judged"]}),
        "positive_slots": len(refs),
        "positive_documents": len(set(positive_document.values())),
    }
    assert tuple(counts.values()) == (97, 51, 35, 26)
    rows = []
    for model, group in terms.groupby("model", sort=True):
        groups = positive_clusters(group, positive_document)
        sums_exact = groups.sum_exact.tolist()
        sizes = groups.terms.to_numpy(dtype=int)
        d = groups.difference.to_numpy(dtype=float)
        assert len(d) == counts["positive_documents"]
        test, used = signed_rank(
            d, alternative="greater", zero_method="wilcox", method="auto"
        )
        nonzero = d[d != 0]
        lower, upper = bootstrap_clusters(groups, resamples=RESAMPLES, seed=SEED)
        rows.append(
            {
                "model": model,
                "n": len(d),
                "nonzero_n": len(nonzero),
                "statistic": float(test.statistic),
                "method_requested": "auto",
                "method_used": used,
                "mean_difference": float(
                    sum(sums_exact, Fraction()) / int(sizes.sum())
                ),
                "ci_lower": float(lower),
                "ci_upper": float(upper),
                "p": float(test.pvalue),
            }
        )
    result = pd.DataFrame(rows)
    result["holm_p"] = holm(result["p"])
    return result, counts


def formulation_ci(
    inputs: AnalysisInputs,
    methods: tuple[str, ...],
    model_ids: tuple[str, ...],
    wordings: tuple[str, ...],
) -> pd.DataFrame:
    """Bootstrap wording means with one shared matrix of sampled terms."""
    frame = inputs.tables["recoverability-concepts"]
    frame = frame[frame.evaluable].copy()
    frame["wording"] = frame.variant_id.str.rsplit(".", n=1).str[-1]
    n = frame.term.nunique()
    indices = np.random.default_rng(20261204).integers(0, n, (10000, n))
    rows = []
    for method, raw_method in zip(
        methods, ("BM25", "Embeddings", "Embeddings (sensitivity)")
    ):
        for suffix, wording in zip(("q1", "q2", "q3"), wordings):
            judged = inputs.tables["judged-ranks"]
            values = judged[
                judged.evaluable
                & judged.method.eq(raw_method)
                & judged.reference_class.eq("positive")
                & judged.variant_id.str.endswith("." + suffix)
            ].sort_values("term")
            rr = 1 / values.judged_rank.to_numpy(dtype=float)
            assert len(rr) == n
            lo, hi = np.quantile(rr[indices].mean(axis=1), [0.025, 0.975])
            expected = inputs.tables["s05c-formulation-means"]
            expected = expected[
                expected.model.eq(model_ids[methods.index(method)])
                & expected["query"].eq(suffix)
            ].mean_ap.item()
            np.testing.assert_allclose(rr.mean(), expected, rtol=5e-12, atol=5e-13)
            rows.append(
                {
                    "method": method,
                    "wording": wording,
                    "mean_ap": rr.mean(),
                    "ci_lower": lo,
                    "ci_upper": hi,
                    "random_ap": inputs.tables["s07-summary"].random_ap.iloc[0],
                }
            )
    return pd.DataFrame(rows)
