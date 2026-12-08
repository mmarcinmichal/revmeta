"""Exploratory statistical tests, Holm adjustment and seeded bootstrap intervals."""

from fractions import Fraction

import numpy as np
import pandas as pd
import scipy
from scipy import stats

from .data import AnalysisInputs

SEED = 20261204
RESAMPLES = 10_000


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
        test = stats.friedmanchisquare(*matrix.to_numpy().T)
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
        test = stats.wilcoxon(
            d, alternative="greater", zero_method="wilcox", method="auto"
        )
        nonzero = d[d != 0]
        ties = len(np.unique(np.abs(nonzero))) < len(nonzero)
        # Pinned SciPy auto policy at n=35: ties/zeros -> asymptotic; otherwise exact.
        used = "asymptotic" if ties or len(nonzero) != len(d) else "exact"
        rng = np.random.default_rng(SEED)
        sampled = d[rng.integers(0, len(d), size=(RESAMPLES, len(d)))].mean(axis=1)
        lower, upper = np.quantile(sampled, [0.025, 0.975])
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
        clusters = {}
        for row in group.itertuples():
            positions = (row.q1, row.q2, row.q3)
            n = int(row.judged_count)
            mean = sum((Fraction(1, int(p)) for p in positions), Fraction()) / len(
                positions
            )
            random = sum((Fraction(1, r) for r in range(1, n + 1)), Fraction()) / n
            clusters.setdefault(positive_document[row.term], []).append(mean - random)
        ordered = [clusters[d] for d in sorted(clusters, key=int)]
        sums_exact = [sum(values, Fraction()) for values in ordered]
        sizes = np.array([len(values) for values in ordered], dtype=int)
        d = np.array([float(total / size) for total, size in zip(sums_exact, sizes)])
        assert len(d) == counts["positive_documents"]
        test = stats.wilcoxon(
            d, alternative="greater", zero_method="wilcox", method="auto"
        )
        nonzero = d[d != 0]
        ties = len(np.unique(np.abs(nonzero))) < len(nonzero)
        # Pinned SciPy auto policy at n=26, as at n=35 in the term-level check.
        used = "asymptotic" if ties or len(nonzero) != len(d) else "exact"
        rng = np.random.default_rng(SEED)
        selected = rng.integers(0, len(d), size=(RESAMPLES, len(d)))
        sums = np.array([float(value) for value in sums_exact])
        # Each sampled document brings all its terms; replicate term counts vary.
        boot = sums[selected].sum(axis=1) / sizes[selected].sum(axis=1)
        lower, upper = np.quantile(boot, [0.025, 0.975])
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
