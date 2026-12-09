"""Build report tables, narrative facts and claim guards from frozen inputs."""

from fractions import Fraction
import json
import re
from .judged_ranks import judged_ranks
from .data import AnalysisInputs, EXPERIMENT

import numpy as np
import pandas as pd
from .statistics import (
    dependence_check,
    exact_scores,
    formulation_ci,
    friedman_test,
    random_comparison,
)

from ..metrics import expected_random_ap

MODELS = {"BM25": "M1", "Embeddings": "M2", "Embeddings (sensitivity)": "M3"}
MODEL_LABELS = {
    "M1": "BM25",
    "M2": "Embeddings (Qwen3)",
    "M3": "Embeddings (sensitivity, bge-m3)",
}
VARIANTS = {"q1": "definition", "q2": "paraphrase", "q3": "plain_language"}


def query_data(inputs: AnalysisInputs) -> pd.DataFrame:
    "Compute query data."
    refs = {c["term"]: c for c in inputs.reference["concepts"] if c["evaluable"]}
    assert len(refs) == 35
    assert all(
        len(c["positive"]) == 1 and len(c["judged"]) in (2, 3) for c in refs.values()
    )
    queries = inputs.concepts[inputs.concepts["evaluable"]].copy()
    queries["query"] = queries["variant_id"].str.rsplit(".", n=1).str[-1]
    assert set(queries["query"]) == set(VARIANTS)
    queries["variant_type"] = queries["query"].map(VARIANTS)
    queries["model"] = queries["method"].map(MODELS)
    assert queries["model"].notna().all()
    positive = inputs.judged[
        inputs.judged["evaluable"] & inputs.judged["reference_class"].eq("positive")
    ]
    merged = queries.merge(
        positive[["term", "variant_id", "method", "judged_rank", "judged_count"]],
        on=["term", "variant_id", "method"],
        validate="one_to_one",
        how="left",
    )
    assert len(merged) == 35 * 3 * 3 and merged["judged_rank"].notna().all()
    merged["position"] = merged["judged_rank"].astype(int)
    merged["reciprocal_rank"] = [float(Fraction(1, p)) for p in merged["position"]]
    # The committed CSV keeps 12 significant digits; use its serialization tolerance.
    np.testing.assert_allclose(
        merged["ap"], merged["reciprocal_rank"], rtol=5e-12, atol=5e-13
    )
    return merged


def term_row(key: tuple, group: pd.DataFrame, labels: dict) -> dict:
    """Aggregate one visible facet/term/model group with exact-fraction differences."""
    facet, term, model = key
    by_query = group.set_index("query")
    assert set(by_query.index) == set(VARIANTS) and len(group) == 3
    positions = [int(by_query.loc[q, "position"]) for q in VARIANTS]
    n = int(group["judged_count"].iloc[0])
    mean, random = exact_scores(positions, n)
    assert float(random) == expected_random_ap(n, 1)
    np.testing.assert_allclose(
        group["random_ap"], float(random), rtol=5e-12, atol=5e-13
    )
    return {
        "facet": labels[facet],
        "term": term,
        "model": model,
        "positions": "(" + ",".join(map(str, positions)) + ")",
        "q1": positions[0],
        "q2": positions[1],
        "q3": positions[2],
        "judged_count": n,
        "mean_ap": float(mean),
        "random_ap": float(random),
        "difference": float(mean - random),
        "strict_3_of_3": all(p == 1 for p in positions),
        "lenient_2_of_3": sum(p == 1 for p in positions) >= 2,
        "definition_only_q1": positions[0] == 1,
    }


def term_data(inputs: AnalysisInputs, queries: pd.DataFrame) -> pd.DataFrame:
    "Compute term data."
    labels = {
        f["facet"]: f["label"] for f in inputs.recoverability["settings"]["facet_order"]
    }
    rows = []
    for (facet, term, model), group in queries.groupby(
        ["facet", "term", "model"], sort=True
    ):
        rows.append(term_row((facet, term, model), group, labels))
    result = pd.DataFrame(rows)
    assert result.groupby("model").size().to_dict() == {m: 35 for m in MODEL_LABELS}
    return result


def worked_example(inputs: AnalysisInputs) -> tuple:
    "Compute worked example."
    term = "revmeta:hasReviewDesign.ScopingReviewDesign"
    rows = inputs.judged[
        (inputs.judged["term"] == term) & (inputs.judged["method"] == "BM25")
    ].copy()
    first = rows[rows["variant_id"].str.endswith(".q1")]
    reference = (
        first[["document_id", "pilot_stratum", "reference_class"]]
        .sort_values("document_id", key=lambda s: s.astype(int))
        .reset_index(drop=True)
    )
    positive = reference.loc[
        reference["reference_class"].eq("positive"), "document_id"
    ].item()
    others = sorted(
        reference.loc[reference["reference_class"].eq("non_positive"), "document_id"],
        key=int,
    )
    assert len(others) == 2
    orders = pd.DataFrame(
        {
            "Position": range(1, 4),
            "D_ref variant A": [positive, *others],
            "D_ref variant B": [positive, *reversed(others)],
        }
    )
    returned = []
    for suffix in VARIANTS:
        group = rows[rows["variant_id"].str.endswith("." + suffix)].sort_values(
            "judged_rank"
        )
        position = int(
            group.loc[group["reference_class"].eq("positive"), "judged_rank"].item()
        )
        ap = float(Fraction(1, position))
        stored = inputs.concepts[
            (inputs.concepts["term"] == term)
            & (inputs.concepts["method"] == "BM25")
            & inputs.concepts["variant_id"].str.endswith("." + suffix)
        ]["ap"].item()
        np.testing.assert_allclose(ap, stored, rtol=5e-12, atol=5e-13)
        returned.append(
            {
                "q": suffix,
                **{
                    f"D_ret pos. {i}": doc
                    for i, doc in enumerate(group["document_id"], 1)
                },
                "position of positive": position,
                "AP": ap,
            }
        )
    return reference, orders, pd.DataFrame(returned)


def fictitious_example() -> pd.DataFrame:
    "Compute fictitious example."
    rows = []
    for q, order in enumerate(
        (("d14", "d6", "d10"), ("d10", "d14", "d6"), ("d14", "d10", "d6")), 1
    ):
        position = order.index("d14") + 1
        rows.append(
            {
                "q": f"q{q}",
                **{f"D_ret pos. {i}": doc for i, doc in enumerate(order, 1)},
                "position of positive": position,
                "AP": float(Fraction(1, position)),
            }
        )
    return pd.DataFrame(rows)


def explanatory_tables() -> tuple:
    "Compute explanatory tables."
    reciprocal = pd.DataFrame(
        {
            "position of positive": [1, 2, 3],
            "AP": [float(Fraction(1, p)) for p in (1, 2, 3)],
        }
    )
    random = pd.DataFrame(
        {
            "judged documents": [3, 2],
            "random AP": [expected_random_ap(n, 1) for n in (3, 2)],
        }
    )
    np.testing.assert_allclose(
        random["random AP"], [11 / 18, 3 / 4], rtol=0, atol=1e-15
    )
    categories = []
    for positions in ((1, 1, 1), (1, 1, 2), (1, 1, 3), (1, 2, 2), (2, 2, 2)):
        categories.append(
            {
                "positions (q1,q2,q3)": str(positions),
                "category": f"{sum(p == 1 for p in positions)}/{len(positions)}",
                "mean AP": float(
                    sum((Fraction(1, p) for p in positions), Fraction())
                    / len(positions)
                ),
            }
        )
    return reciprocal, random, pd.DataFrame(categories)


def sanity_tables(
    inputs: AnalysisInputs, queries: pd.DataFrame, terms: pd.DataFrame
) -> tuple:
    "Compute sanity tables."
    ties = []
    for model, group in queries.groupby("model", sort=True):
        ties.append(
            {
                "model": model,
                "query_rows": len(group),
                "rows_with_tied_boundary_groups": int(
                    (group["tied_boundary_groups"] > 0).sum()
                ),
                "rows_with_ap_tie_aware_not_equal_ap": int(
                    (group["ap_tie_aware"] != group["ap"]).sum()
                ),
            }
        )
    unique = terms[terms["model"].eq("M1")]
    sizes = unique.groupby("judged_count").size().rename("terms").reset_index()
    by_size = (
        terms.groupby(["model", "judged_count"])
        .agg(terms=("term", "size"), mean_difference=("difference", "mean"))
        .reset_index()
    )
    refs = pd.DataFrame(
        [
            {k: c[k] for k in ("term", "facet", "evaluable")}
            for c in inputs.reference["concepts"]
        ]
    )
    coverage = refs.groupby("evaluable").size().rename("terms").reset_index()
    reasons = (
        pd.Series(
            [
                reason
                for c in inputs.reference["concepts"]
                if not c["evaluable"]
                for reason in c["not_evaluable_reasons"]
            ],
            dtype=str,
        )
        .value_counts()
        .rename_axis("reason")
        .reset_index(name="terms")
    )
    facets = (
        refs.groupby("facet")
        .agg(inventory_terms=("term", "size"), evaluable_terms=("evaluable", "sum"))
        .reset_index()
    )
    labels = {
        f["facet"]: f["label"] for f in inputs.recoverability["settings"]["facet_order"]
    }
    facets["facet"] = facets["facet"].map(labels)
    facets["not_evaluable_terms"] = (
        facets["inventory_terms"] - facets["evaluable_terms"]
    )
    return pd.DataFrame(ties), sizes, by_size, coverage, reasons, facets


def coverage_levels(inputs: AnalysisInputs) -> tuple:
    """Vocabulary, observed query/test scope, and evaluable scope; no new grouping."""
    from .data import EXPERIMENT, VOCABULARY

    registry = {r["term"]: r["property"] for r in inputs.registry["terms"]}
    vocabulary = set(registry)
    query_scope = set(inputs.concepts["term"])
    test_scope = {r["term"] for r in inputs.reference["concepts"]}
    evaluable = {r["term"] for r in inputs.reference["concepts"] if r["evaluable"]}
    assert query_scope == test_scope and evaluable <= test_scope <= vocabulary
    facets = lambda selected: {registry[term] for term in selected}
    levels = pd.DataFrame(
        [
            {
                "level": "Vocabulary",
                "facets": len(facets(vocabulary)),
                "concepts": len(vocabulary),
                "source_paths": f"{VOCABULARY}/registry.json",
            },
            {
                "level": "SCALE-97 query and test scope",
                "facets": len(facets(test_scope)),
                "concepts": len(test_scope),
                "source_paths": f"{EXPERIMENT}/tables/recoverability-concepts.csv; {EXPERIMENT}/reference/reference.json",
            },
            {
                "level": "Evaluable",
                "facets": len(facets(evaluable)),
                "concepts": len(evaluable),
                "source_paths": f"{EXPERIMENT}/reference/reference.json",
            },
        ]
    )
    assert list(zip(levels["facets"], levels["concepts"])) == [
        (14, 102),
        (12, 97),
        (10, 35),
    ]
    missing = pd.Series([registry[term] for term in vocabulary - test_scope], dtype=str)
    uncovered = (
        missing.value_counts()
        .rename_axis("facet")
        .reset_index(name="concepts_not_covered")
        .sort_values("facet")
    )
    uncovered["source_paths"] = (
        f"{VOCABULARY}/registry.json; {EXPERIMENT}/reference/reference.json"
    )
    return levels, uncovered.reset_index(drop=True)


def position_stability(terms: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Describe positive-position stability without invoking a statistical test."""
    positions = terms[["facet", "term", "model", "q1", "q2", "q3"]].copy()
    positions["stable"] = positions[["q1", "q2", "q3"]].nunique(axis=1).eq(1)
    counts = (
        positions.groupby("model")
        .agg(terms=("term", "size"), stable_terms=("stable", "sum"))
        .reset_index()
    )
    return positions, counts


def formulation_means(queries: pd.DataFrame) -> pd.DataFrame:
    """Average query reciprocal ranks by model, suffix and formulation type."""
    means = (
        queries.groupby(["model", "query", "variant_type"])
        .agg(terms=("term", "size"), mean_ap=("reciprocal_rank", "mean"))
        .reset_index()
    )
    return means


def stability_tables(queries: pd.DataFrame, terms: pd.DataFrame) -> tuple:
    """Build the established summary tables from the same analytical stages."""
    positions, counts = position_stability(terms)
    return positions, counts, friedman_test(queries, tuple(VARIANTS)), formulation_means(queries)


MAIN_COLUMNS = [
    "facet",
    "term",
    "model",
    "positions",
    "mean_ap",
    "random_ap",
    "difference",
    "strict_3_of_3",
    "lenient_2_of_3",
    "definition_only_q1",
]


def recoverability_tables(terms: pd.DataFrame) -> tuple:
    "Compute recoverability tables."
    metrics = MAIN_COLUMNS[3:]
    wide = terms.pivot(index=["facet", "term"], columns="model", values=metrics)
    wide = wide.reindex(columns=pd.MultiIndex.from_product([metrics, MODEL_LABELS]))
    wide = wide.swaplevel(axis=1).sort_index(axis=1, level=0, sort_remaining=False)
    wide.columns = [f"{model} {metric}" for model, metric in wide.columns]
    criteria = (
        terms.groupby("model")
        .agg(
            terms=("term", "size"),
            Strict=("strict_3_of_3", "sum"),
            Lenient=("lenient_2_of_3", "sum"),
            Definition_only=("definition_only_q1", "sum"),
        )
        .reset_index()
    )
    strict = terms.groupby(["facet", "term"])["strict_3_of_3"].all()
    strict = strict[strict].reset_index()[["facet", "term"]]
    return terms[MAIN_COLUMNS], wide.reset_index(), criteria, strict


def dependence_summary(
    term_results: pd.DataFrame, document_results: pd.DataFrame
) -> pd.DataFrame:
    "Compute dependence summary."
    names = {
        "n": "document_n",
        "nonzero_n": "document_nonzero_n",
        "statistic": "document_statistic",
        "method_requested": "document_method_requested",
        "method_used": "document_method_used",
        "mean_difference": "cluster_mean_difference",
        "ci_lower": "cluster_ci_lower",
        "ci_upper": "cluster_ci_upper",
        "p": "document_p",
        "holm_p": "document_holm_p",
    }
    return term_results.merge(
        document_results.rename(columns=names), on="model", validate="one_to_one"
    )


def facet_table(inputs: AnalysisInputs) -> pd.DataFrame:
    "Compute facet table."
    labels = {
        f["facet"]: f["label"] for f in inputs.recoverability["settings"]["facet_order"]
    }
    rows = []
    for facet in inputs.summary["facet"].drop_duplicates():
        group = inputs.summary[inputs.summary["facet"].eq(facet)]
        first = group.iloc[0]
        row = {
            "facet": labels.get(facet, facet),
            "evaluable_terms": int(first["evaluable_concepts"]),
            "inventory_terms": int(first["inventory_concepts"]),
            "coverage": f"{int(first['agreed'])}/{int(first['planned'])}",
            "agreed_positives": int(first["positives"]),
            "random_ap": float(first["random_ap"]),
        }
        for _, record in group.iterrows():
            row[MODELS[record["method"]] + " mean_ap"] = record["ap"]
        rows.append(row)
    return pd.DataFrame(rows)


FATES = (
    "rejected in at least one series",
    "discordant",
    "both non-positive",
    "unresolved",
    "positive (no consensus non-candidate)",
)


def matched_fate(inputs: AnalysisInputs) -> pd.DataFrame:
    """Use export strata for pair identity and existing reference states/exclusions."""
    matched = {}
    for series in ("A", "B"):
        pairs = {}
        for record in inputs.exports[series]["records"]:
            if record["pilot_stratum"] == "matched":
                pairs.setdefault(record["term"], []).append(record["document_id"])
        matched[series] = pairs
    rows = []
    for concept in inputs.reference["concepts"]:
        if concept["evaluable"]:
            continue
        term = concept["term"]
        a, b = (matched[s].get(term, []) for s in ("A", "B"))
        if len(a) != 1 or a != b:
            raise ValueError(f"Expected one shared matched-stratum publication: {term}")
        document = a[0]
        excluded = {e["document_id"]: e["reason"] for e in concept["excluded"]}
        reason = excluded.get(document)
        if reason in ("rejected", "discordant", "unresolved"):
            fate = FATES[0] if reason == "rejected" else reason
        elif reason is None and document in concept["non_positive"]:
            fate = FATES[2]
        elif (
            reason is None
            and document in concept["positive"]
            and ("no_consensus_non_candidates" in concept["not_evaluable_reasons"])
        ):
            fate = FATES[4]
        else:
            raise ValueError(
                f"Unclassified matched-publication fate: {term}, {document}, {reason}"
            )
        rows.append(
            {
                "fate": fate,
                "facet": concept["facet"],
                "term": term,
                "document_id": document,
                "series_A_state": concept["series_states"]["A"][document],
                "series_B_state": concept["series_states"]["B"][document],
            }
        )
    frame = pd.DataFrame(rows)
    if not frame.empty:
        frame["_order"] = frame["fate"].map({name: i for i, name in enumerate(FATES)})
        frame = (
            frame.sort_values(["_order", "term"])
            .drop(columns="_order")
            .reset_index(drop=True)
        )
    return frame


METHODS = ("BM25", "Qwen3", "bge-m3")

MODEL_IDS = ("M1", "M2", "M3")

WORDINGS = ("Definition", "Paraphrase", "Plain language")

EXAMPLE = "revmeta:hasReviewDesign.ScopingReviewDesign"

FATE_LABELS = (
    "Rejected by the structural validator in at least one series",
    "The two series disagree",
    "Both series: concept does not apply",
    "Unresolved in at least one series",
    "Agreed positive, but no consensus non-candidate",
)


def concept_name(term: str) -> str:
    """Compute concept name."""
    local = term.rsplit(".", 1)[-1]
    spaced = re.sub("(?<=[a-z])(?=[A-Z])", " ", local)
    return spaced[:1] + spaced[1:].lower()


def rejection_reasons(inputs: AnalysisInputs) -> pd.DataFrame:
    """Compute rejection reasons."""
    rows = []
    all_rules = {
        error.split(": ", 1)[-1]
        for export in inputs.exports.values()
        for record in export["records"]
        if not record["mechanically_valid"]
        for error in record["errors"]
    }
    assert len(all_rules) == 1, "G10: multiple structural error rules"
    rule = next(iter(all_rules))
    for series, export in inputs.exports.items():
        rejected = [r for r in export["records"] if not r["mechanically_valid"]]
        only_rule = sum(
            (
                bool(r["errors"])
                and {e.split(": ", 1)[-1] for e in r["errors"]} == {rule}
                for r in rejected
            )
        )
        rows.append(
            {
                "series": series,
                "records": len(export["records"]),
                "rejected_records": len(rejected),
                "rejected_with_only_rule_error": only_rule,
                "rule_error": rule,
            }
        )
    result = pd.DataFrame(rows)
    assert result.rejected_records.eq(result.rejected_with_only_rule_error).all(), (
        "G10: rejected record without the rule error"
    )
    return result


def example_positions(inputs: AnalysisInputs) -> pd.DataFrame:
    """Compute example positions."""
    frame = inputs.tables["judged-ranks"]
    frame = frame[frame.term.eq(EXAMPLE)].copy()
    frame["method"] = frame["method"].map(
        {"BM25": "BM25", "Embeddings": "Qwen3", "Embeddings (sensitivity)": "bge-m3"}
    )
    frame["wording"] = (
        frame.variant_id.str.rsplit(".", n=1)
        .str[-1]
        .map(dict(zip(("q1", "q2", "q3"), WORDINGS)))
    )
    metrics = inputs.tables["recoverability-concepts"]
    frame["ap"] = [
        metrics[
            metrics.term.eq(EXAMPLE) & metrics.variant_id.eq(v) & metrics.method.eq(m)
        ].ap.item()
        for v, m in zip(
            frame.variant_id, inputs.tables["judged-ranks"].loc[frame.index, "method"]
        )
    ]
    for (_, _), group in frame.groupby(["method", "wording"]):
        rank = group.loc[group.reference_class.eq("positive"), "judged_rank"].item()
        np.testing.assert_allclose(group.ap, 1 / rank, rtol=5e-12, atol=5e-13)
    return (
        frame[
            [
                "method",
                "wording",
                "judged_rank",
                "document_id",
                "pilot_stratum",
                "reference_class",
                "ap",
            ]
        ]
        .sort_values(
            ["method", "wording", "judged_rank"],
            key=lambda s: (
                s.map(
                    {
                        v: i
                        for i, v in enumerate(
                            METHODS if s.name == "method" else WORDINGS
                        )
                    }
                )
                if s.name in ("method", "wording")
                else s
            ),
        )
        .reset_index(drop=True)
    )


def definition_chance(reference: dict) -> pd.DataFrame:
    """Return the existing sum of first-place expectations for the definition query."""
    refs = [c for c in reference["concepts"] if c["evaluable"]]
    chance = float(sum((Fraction(1, len(c["judged"])) for c in refs), Fraction()))
    return pd.DataFrame([{"expected_first": chance, "concepts": len(refs)}])


def descriptive_data(inputs: AnalysisInputs) -> dict:
    """Compute descriptive data."""
    t = inputs.tables
    example = example_positions(inputs)
    rejection = rejection_reasons(inputs)
    fate = t["s04c-matched-fate"].fate.value_counts().reindex(FATES, fill_value=0)
    fate = pd.DataFrame(
        {"fate": FATES, "label": FATE_LABELS, "concepts": fate.to_numpy()}
    )
    not_evaluable = sum((not c["evaluable"] for c in inputs.reference["concepts"]))
    assert fate.concepts.sum() == not_evaluable
    fate["share"] = fate.concepts / not_evaluable
    patterns = []
    for model, method in zip(MODEL_IDS, METHODS):
        rows = t["s06-term-recoverability"][
            t["s06-term-recoverability"].model.eq(model)
        ]
        p = (
            rows.positions.str.strip("()")
            .str.split(",")
            .apply(lambda r: tuple(map(int, r)))
        )
        first = sum((v == (1, 1, 1) for v in p))
        same_not = sum((len(set(v)) == 1 and v[0] != 1 for v in p))
        changes = sum((len(set(v)) > 1 for v in p))
        strict = t["s06-criterion-counts"].set_index("model").loc[model, "Strict"]
        stable = t["s05a-stable-counts"].set_index("model").loc[model, "stable_terms"]
        assert (
            first + same_not + changes == len(rows)
            and first == strict
            and (first + same_not == stable)
        )
        patterns.append(
            {
                "method": method,
                "same_position_first": first,
                "same_position_not_first": same_not,
                "position_changes": changes,
            }
        )
    heatmap = t["s06-term-recoverability"][
        ["facet", "term", "model", "positions"]
    ].copy()
    heatmap["method"] = heatmap.model.map(dict(zip(MODEL_IDS, METHODS)))
    heatmap["display_name"] = heatmap.term.map(concept_name)
    heatmap["first_count"] = (
        heatmap.positions.str.strip("()")
        .str.split(",")
        .apply(lambda v: sum((int(p) == 1 for p in v)))
    )
    heatmap = heatmap[
        ["facet", "term", "display_name", "method", "positions", "first_count"]
    ]
    summary = t["s07-summary"]
    table1 = []
    for model, method in zip(MODEL_IDS, METHODS):
        r = summary[summary.model.eq(model)].iloc[0]
        above = r.share_above_random * r.n
        assert np.isclose(above, round(above))
        table1.append(
            {
                "Method": method,
                "Mean AP": r.mean_ap,
                "Random AP": r.random_ap,
                "Difference": r.mean_difference,
                "95% CI": json.dumps([float(r.ci_lower), float(r.ci_upper)]),
                "Concepts above random": round(above),
                "Holm p (concepts)": r.holm_p,
                "Holm p (publications)": r.document_holm_p,
                "95% CI (publications)": json.dumps(
                    [float(r.cluster_ci_lower), float(r.cluster_ci_upper)]
                ),
            }
        )
    return {
        "s03-example-positions": example,
        "s04d-rejection-reasons": rejection,
        "s04e-matched-fate-counts": fate,
        "s05d-formulation-ci": formulation_ci(inputs, METHODS, MODEL_IDS, WORDINGS),
        "s05e-position-patterns": pd.DataFrame(patterns),
        "s06-chance-definition": definition_chance(inputs.reference),
        "s06-concept-heatmap": heatmap,
        "t1-experiment1": pd.DataFrame(table1),
    }


def claim_guards(inputs: AnalysisInputs, derived: dict) -> None:
    """Compute claim guards."""
    t = inputs.tables
    summary = t["s07-summary"].set_index("model").loc[list(MODEL_IDS)]
    assert (summary.mean_difference.gt(0) & summary.holm_p.lt(0.05)).all(), "G1"
    r = summary.loc["M1"]
    assert r.document_holm_p < 0.05 and r.cluster_ci_lower > 0, "G2"
    r = summary.loc["M3"]
    assert r.document_holm_p < 0.05 and 0 < r.cluster_ci_lower < 0.01, (
        "G3: bge-m3 publication-level lower bound close to zero requires "
        "0 < cluster_ci_lower < 0.01"
    )
    r = summary.loc["M2"]
    assert r.document_holm_p < 0.05 and r.cluster_ci_lower < 0 < r.cluster_ci_upper, (
        "G4"
    )
    assert (
        summary.mean_difference.idxmax() == "M1" and summary.holm_p.idxmin() == "M1"
    ), "G5"
    assert t["s05b-friedman"].holm_p.ge(0.05).all(), "G6"
    stable = t["s05a-stable-counts"].set_index("model")
    n = int(stable.terms.iloc[0])
    assert (
        all(
            (
                stable.loc[m, "stable_terms"] > n / 2
                and stable.loc[m, "stable_terms"] > stable.loc["M1", "stable_terms"]
                for m in ["M2", "M3"]
            )
        )
        and n - stable.loc["M1", "stable_terms"] > n / 2
    ), "G7"
    spread = (
        t["s05c-formulation-means"]
        .groupby("model")
        .mean_ap.agg(lambda v: v.max() - v.min())
    )
    assert spread.idxmax() == "M1", "G8"
    ex = derived["s03-example-positions"]
    positive = ex[ex.reference_class.eq("positive")]
    ps = {m: tuple(positive[positive.method.eq(m)].judged_rank) for m in METHODS}
    random = float(
        sum((Fraction(1, i) for i in range(1, len(ex.document_id.unique()) + 1)))
        / len(ex.document_id.unique())
    )
    assert (
        np.mean([1 / p for p in ps["BM25"]]) < random
        and sum((p == 1 for p in ps["BM25"])) == 0
    ), "G9"
    assert (
        ps["Qwen3"] == (1, 1, 1)
        and sum((p == 1 for p in ps["bge-m3"])) >= 2
        and (ps["bge-m3"][0] != 1)
    ), "G9"
    fate = derived["s04e-matched-fate-counts"]
    rej = derived["s04d-rejection-reasons"]
    assert fate.loc[fate.fate.eq(FATES[0]), "concepts"].item() == fate.concepts.max(), (
        "G10"
    )
    assert rej.rejected_records.eq(rej.rejected_with_only_rule_error).all(), "G10"
    assert (
        t["s06-criterion-counts"].Definition_only
        > derived["s06-chance-definition"].expected_first.item()
    ).all(), "G11"


def compute_tables(inputs: AnalysisInputs) -> dict[str, pd.DataFrame]:
    """Compute each report table once from the frozen source inputs."""
    inputs.judged = judged_ranks(inputs)
    queries = query_data(inputs)
    terms = term_data(inputs, queries)
    tables = {
        "judged-ranks": inputs.judged,
        "recoverability-concepts": inputs.concepts,
        "recoverability-results": inputs.summary,
    }
    reference, orders, returned = worked_example(inputs)
    tables.update(
        zip(
            ("s02a-reference-documents", "s02a-reference-orders", "s02b-bm25-orders"),
            (reference, orders, returned),
        )
    )
    tables["s02c-fictitious-orders"] = fictitious_example()
    tables.update(
        zip(
            ("s03-reciprocal-rank", "s03-random-ap-formula", "s03-success-categories"),
            explanatory_tables(),
        )
    )
    tables.update(
        zip(
            (
                "s04a-ties",
                "s04b-judged-set-sizes",
                "s04b-difference-by-size",
                "s04c-coverage",
                "s04c-not-evaluable-reasons",
                "s04c-terms-per-facet",
            ),
            sanity_tables(inputs, queries, terms),
        )
    )
    tables.update(
        zip(("s04c-coverage-levels", "s04c-uncovered-facets"), coverage_levels(inputs))
    )
    tables["s04c-matched-fate"] = matched_fate(inputs)
    tables.update(
        zip(
            (
                "s05a-positive-positions",
                "s05a-stable-counts",
                "s05b-friedman",
                "s05c-formulation-means",
            ),
            stability_tables(queries, terms),
        )
    )
    tables.update(
        zip(
            (
                "s06-term-recoverability",
                "s06-term-wide",
                "s06-criterion-counts",
                "s06-strict-all-models",
            ),
            recoverability_tables(terms),
        )
    )
    term_results = random_comparison(terms)
    document_results, _ = dependence_check(inputs, terms)
    for model in MODEL_IDS:
        tables["s07-" + model] = term_results[term_results.model.eq(model)]
    tables["s07-dependence-check"] = document_results
    tables["s07-summary"] = dependence_summary(term_results, document_results)
    tables["s09-facets"] = facet_table(inputs)
    inputs.tables = tables
    tables.update(descriptive_data(inputs))
    return tables


def p_value(value: float) -> str:
    """Format p value."""
    return "< 0.001" if value < 0.001 else f"{value:.3f}"


DESIGN_BOXES = (
    ("B1", "RevMeta vocabulary\n{vocab_concepts} concepts · {vocab_facets} facets"),
    (
        "B2",
        "SCALE-97 study\n{scale_concepts} concepts · {scale_facets} facets\n{pdfs} publications",
    ),
    (
        "B3",
        "Planned pairs\n{pairs} concept–publication pairs\n(matched · boundary · contrast)",
    ),
    (
        "B4",
        "Reference: two profiling series\n{pos} agreed positives\n{nonpos} consensus non-candidates\n{excluded} pairs excluded",
    ),
    ("B5b", "Not evaluable\n{not_evaluable} concepts\n(Figure 3)"),
    (
        "B5a",
        "Evaluable\n{evaluable} concepts · {evaluable_facets} facets\n1 positive + {nonpos_min}–{nonpos_max} non-candidates",
    ),
    ("B6", "Queries from the definition\n3 per concept"),
    ("B7", "Retrieval methods\nBM25 · Qwen3 · bge-m3"),
    ("B8", "{rankings} rankings\nof {judged_min}–{judged_max} judged publications"),
    ("B9", "Score\nAP vs random-order AP"),
)


def design_flow(facts: dict[str, str]) -> pd.DataFrame:
    """Build the in-memory design-flow table from the rendered report facts."""
    from string import Formatter

    rows = []
    for box, label in DESIGN_BOXES:
        values = {key: facts[key] for _, key, _, _ in Formatter().parse(label) if key}
        rows.append(
            {
                "box_id": box,
                "label_template": label,
                "values_used": json.dumps(values, sort_keys=True, ensure_ascii=False),
            }
        )
    assert len(rows) == len({r["box_id"] for r in rows}) == 10
    return pd.DataFrame(rows)


def report_facts(
    inputs: AnalysisInputs, derived: dict[str, pd.DataFrame]
) -> dict[str, str]:
    """Render the report placeholders from the already-computed, guarded tables."""
    claim_guards(inputs, derived)
    t = inputs.tables
    F = {}

    def put(name, value, fmt=None):
        value = value.item() if isinstance(value, np.generic) else value
        rendered = fmt(value) if fmt else str(value)
        F[name] = rendered

    integer = lambda v: str(int(v))
    ap = lambda v: f"{v:.2f}"
    signed = lambda v: f"{v:+.2f}"
    for prefix, level in [
        ("vocab", "Vocabulary"),
        ("scale", "SCALE-97 query and test scope"),
        ("evaluable", "Evaluable"),
    ]:
        r = t["s04c-coverage-levels"].set_index("level").loc[level]
        put(
            prefix + "_concepts" if prefix != "evaluable" else "evaluable",
            r.concepts,
            integer,
        )
        put(prefix + "_facets", r.facets, integer)
    put(
        "uncovered_concepts",
        t["s04c-uncovered-facets"].concepts_not_covered.sum(),
        integer,
    )
    put("uncovered_facets", len(t["s04c-uncovered-facets"]), integer)
    refpath = f"{EXPERIMENT}/reference/reference.json"
    refs = inputs.reference["concepts"]
    for name, key in [
        ("pairs", "planned"),
        ("pos", "positive"),
        ("nonpos", "non_positive"),
    ]:
        put(name, sum((c["counts"][key] for c in refs)), integer)
    for reason in ("rejected", "discordant", "unresolved"):
        put(reason, sum((c["counts"]["excluded"][reason] for c in refs)), integer)
    put("excluded", sum((sum(c["counts"]["excluded"].values()) for c in refs)), integer)
    docs = {d for c in refs for series in c["series_states"].values() for d in series}
    assert len(docs) == len(inputs.freeze["selected_documents"])
    put("pdfs", len(docs), integer)
    put("not_evaluable", int(F["scale_concepts"]) - int(F["evaluable"]), integer)
    for name, reason in [
        ("no_pos", "no_agreed_positives"),
        ("no_nonpos", "no_consensus_non_candidates"),
    ]:
        put(
            name,
            t["s04c-not-evaluable-reasons"].set_index("reason").loc[reason, "terms"],
            integer,
        )
    for name, n in [
        ("min", t["s04b-judged-set-sizes"].judged_count.min()),
        ("max", t["s04b-judged-set-sizes"].judged_count.max()),
    ]:
        put("judged_" + name, n, integer)
        put("nonpos_" + name, n - 1, integer)
    judged = t["judged-ranks"]
    rankings = judged[judged.evaluable][
        ["term", "variant_id", "method"]
    ].drop_duplicates()
    assert len(rankings) == int(F["evaluable"]) * 9
    put("rankings", len(rankings), integer)
    summary = t["s07-summary"].set_index("model")
    put("d_min", summary.mean_difference.min(), signed)
    put("d_max", summary.mean_difference.max(), signed)
    assert summary.document_n.nunique() == 1 and summary.random_ap.nunique() == 1
    put("pos_docs", summary.document_n.iloc[0], integer)
    put("random_ap", summary.random_ap.iloc[0], ap)
    for n in (3, 2):
        put(
            "rand" + str(n),
            float(sum((Fraction(1, i) for i in range(1, n + 1))) / n),
            ap,
        )
    mappings = [
        ("ap", "mean_ap", ap),
        ("d", "mean_difference", signed),
        ("ci", "ci_lower", signed),
        ("above", "share_above_random", integer),
        ("p", "holm_p", p_value),
        ("pd", "document_holm_p", p_value),
        ("cl", "cluster_ci_lower", signed),
    ]
    for model, key in zip(MODEL_IDS, ("bm25", "qwen", "bge")):
        r = summary.loc[model]
        for prefix, col, fmt in mappings:
            if prefix in ("ci", "cl"):
                for suffix, column in [
                    ("lo", col),
                    ("hi", col.replace("lower", "upper")),
                ]:
                    put(f"{prefix}_{key}_{suffix}", r[column], fmt)
            else:
                value = r[col] * int(F["evaluable"]) if prefix == "above" else r[col]
                if prefix == "above":
                    assert np.isclose(value, round(value))
                    value = round(value)
                put(prefix + "_" + key, value, fmt)
        for q in ("q1", "q2", "q3"):
            v = t["s05c-formulation-means"]
            put(
                f"fm_{key}_{q}",
                v[v.model.eq(model) & v["query"].eq(q)].mean_ap.item(),
                ap,
            )
        put(
            "f_" + key,
            t["s05b-friedman"].set_index("model").loc[model, "holm_p"],
            p_value,
        )
        stable = t["s05a-stable-counts"].set_index("model").loc[model, "stable_terms"]
        put("stable_" + key, stable, integer)
        put("unstable_" + key, int(F["evaluable"]) - stable, integer)
        for prefix, col in [
            ("s", "Strict"),
            ("l", "Lenient"),
            ("q", "Definition_only"),
        ]:
            put(
                prefix + "_" + key,
                t["s06-criterion-counts"].set_index("model").loc[model, col],
                integer,
            )
        ex = derived["s03-example-positions"]
        pos = ex[
            ex.method.eq(METHODS[MODEL_IDS.index(model)])
            & ex.reference_class.eq("positive")
        ]
        positions = pos.judged_rank.astype(int).tolist()
        put("ex_pos_" + key, positions, lambda v: f"{v[0]}, {v[1]} and {v[2]}")
        put("ex_ap_" + key, float(np.mean([1 / v for v in positions])), ap)
    for name, operation in [("fm_min", "min"), ("fm_max", "max")]:
        put(name, getattr(t["s05c-formulation-means"].mean_ap, operation)(), ap)
    for name, op in [("strict_min", "min"), ("strict_max", "max")]:
        put(name, getattr(t["s06-criterion-counts"].Strict, op)(), integer)
    strict = t["s06-strict-all-models"]
    names = [concept_name(v) for v in strict.term]
    put("strict_all", len(strict), integer)
    put("strict_all_names", names, lambda v: ", ".join(v[:-1]) + " and " + v[-1])
    put(
        "chance_q1",
        derived["s06-chance-definition"].expected_first.item(),
        lambda v: f"{v:.1f}",
    )
    example = next((c for c in inputs.variants["concepts"] if c["term"] == EXAMPLE))
    for v in example["variants"]:
        suffix = v["variant_id"].rsplit(".", 1)[-1]
        put(suffix + "_text", v["text"])
    ex = derived["s03-example-positions"]
    unique = ex[["document_id", "pilot_stratum"]].drop_duplicates()
    for name, stratum in [
        ("ex_pos", "matched"),
        ("ex_boundary", "boundary"),
        ("ex_contrast", "contrast"),
    ]:
        put(name, unique[unique.pilot_stratum.eq(stratum)].document_id.item())
    put(
        "ex_rand",
        float(sum((Fraction(1, i) for i in range(1, len(unique) + 1))) / len(unique)),
        ap,
    )
    fate = derived["s04e-matched-fate-counts"]
    for name, category in zip(
        (
            "fate_rejected",
            "fate_discordant",
            "fate_both_non",
            "fate_unresolved",
            "fate_pos_only",
        ),
        FATES,
    ):
        put(name, fate[fate.fate.eq(category)].concepts.item(), integer)
    rej = derived["s04d-rejection-reasons"].set_index("series")
    for series in ("A", "B"):
        put("rej_" + series, rej.loc[series, "rejected_records"], integer)
    put("rule_error", rej.rule_error.iloc[0])
    facets = t["s09-facets"]
    facets = facets[facets.facet.ne("Overall")]
    for name, op in [("facet_min", "min"), ("facet_max", "max")]:
        put(name, getattr(facets.evaluable_terms, op)(), integer)
    put("facets_n", len(facets), integer)
    put(
        "facets_below",
        facets[[m + " mean_ap" for m in MODEL_IDS]]
        .lt(facets.random_ap, axis=0)
        .any(axis=1)
        .sum(),
        integer,
    )
    return F
