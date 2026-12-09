"""Pure frozen-scope reference construction and scoring of saved rankings."""

from __future__ import annotations

import math
import re
from fractions import Fraction
from itertools import groupby

from .io import document_id, ids
from .metrics import METHODS, expected_random_ap

SCHEMA_VERSION = 2
EXCLUSIONS = ("missing", "rejected", "unresolved", "discordant")

def _sha(value: object) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        raise ValueError("Expected a SHA-256 hex digest")
    return value

def scope(freeze: dict, term: str) -> list[str]:
    """Return the frozen planned document IDs of one concept."""
    return ids(
        freeze.get("concept_scopes", {}).get(
            term, [d["document_id"] for d in freeze["selected_documents"]]
        )
    )



def bound(value: dict, kind: str, freeze_sha256: str, freeze: dict) -> None:
    """Match an in-memory artifact to the already pinned freeze identity."""
    if (
        value.get("kind") != kind
        or value.get("schema_version") != SCHEMA_VERSION
        or value.get("freeze", {}).get("sha256") != freeze_sha256
        or value.get("scientific_lock") != freeze["accepted_scientific_lock"]
    ):
        raise ValueError(f"Not a path-B {kind} artifact of this exact freeze")


def series_states(export: dict, freeze: dict) -> dict:
    """Apply the unchanged admission and Gate-vector rule to one series."""
    if (
        not export.get("series_id")
        or export.get("scientific_lock") != freeze["accepted_scientific_lock"]
    ):
        raise ValueError("Profile series and scientific lock must match the freeze")
    p = export.get("provenance", {})
    for field in ("study_id", "model_id", "run_id", "evaluator_module"):
        if not isinstance(p.get(field), str) or not p[field]:
            raise ValueError("Profile provenance requires study/model/run/evaluator identity")
    for field in (
        "study_sha256",
        "archived_results_zip_sha256",
        "evaluator_sha256",
        "contract_sha256",
    ):
        _sha(p.get(field))
    if p["contract_sha256"] != freeze["accepted_scientific_lock"]["contract"]["sha256"]:
        raise ValueError("Profile provenance contract differs from the freeze")
    grid = {(d, c["term"]) for c in freeze["concepts"] for d in scope(freeze, c["term"])}
    states = {}
    for r in export["records"]:
        document_id(r.get("document_id"))
        key = r["document_id"], r.get("term")
        if key not in grid or key in states or type(r.get("mechanically_valid")) is not bool:
            raise ValueError(
                "Profile pair outside planned grid, duplicated or without admission flag"
            )
        if not r["mechanically_valid"]:
            states[key] = "rejected"
            continue
        gates = r.get("gates")
        if (
            not isinstance(gates, list)
            or not gates
            or any(
                not g.get("gate_id") or g.get("result") not in {"met", "not_met", "uncertain"}
                for g in gates
            )
            or len({g["gate_id"] for g in gates}) != len(gates)
        ):
            raise ValueError("Admitted pair requires a nonempty valid Gate vector")
        results = {g["result"] for g in gates}
        positive = results == {"met"}
        if type(r.get("all_gates_met")) is not bool or r["all_gates_met"] != positive:
            raise ValueError("Stored all_gates_met is inconsistent with the exported Gate vector")
        states[key] = (
            "positive" if positive else "unresolved" if "uncertain" in results else "non_positive"
        )
    return {key: states.get(key, "missing") for key in grid}


def reference_data(freeze: dict, a: dict, b: dict) -> dict:
    """Construct reference classes from the two frozen state series, in memory."""
    if a["series_id"] == b["series_id"]:
        raise ValueError("Reference requires two distinct profile series")
    states = {"A": series_states(a, freeze), "B": series_states(b, freeze)}
    identity = ("study_sha256", "model_id", "run_id", "archived_results_zip_sha256")
    if tuple(a["provenance"][k] for k in identity) == tuple(b["provenance"][k] for k in identity):
        raise ValueError("Reference requires distinct profile run identities")
    output = {}
    output.update(
        schema_version=2,
        reference_rule=freeze["reference_rule"],
        series_ids={"A": a["series_id"], "B": b["series_id"]},
        concepts=[],
    )
    for c in freeze["concepts"]:
        term = c["term"]
        pos, nonpos, excluded = [], [], []
        classified = {s: {} for s in states}
        for doc in scope(freeze, term):
            pair = [states[s][doc, term] for s in states]
            for s in states:
                classified[s][doc] = states[s][doc, term]
            if pair == ["positive", "positive"]:
                pos.append(doc)
            elif pair == ["non_positive", "non_positive"]:
                nonpos.append(doc)
            else:
                reason = next((r for r in EXCLUSIONS[:-1] if r in pair), "discordant")
                excluded.append({"document_id": doc, "reason": reason})
        judged = ids(pos + nonpos)
        output["concepts"].append(
            {
                **c,
                "positive": pos,
                "non_positive": nonpos,
                "judged": judged,
                "excluded": excluded,
                "series_states": classified,
                "evaluable": bool(pos and nonpos),
                "not_evaluable_reasons": (["no_agreed_positives"] if not pos else [])
                + (["no_consensus_non_candidates"] if not nonpos else []),
                "counts": {
                    "planned": len(scope(freeze, term)),
                    "positive": len(pos),
                    "non_positive": len(nonpos),
                    "agreed": len(judged),
                    "excluded": {r: sum(d["reason"] == r for d in excluded) for r in EXCLUSIONS},
                },
            }
        )
    return output


def average_precision(ranking: list[dict], positive: set[str]) -> float | None:
    """Compute the existing AP over a judged-document order."""
    if not positive:
        return None
    hits, terms = 0, []
    for rank, row in enumerate(ranking, 1):
        if row["document_id"] in positive:
            hits += 1
            terms.append(hits / rank)
    return math.fsum(terms) / len(positive)


def tie_diagnostics(ranking: list[dict], positive: set[str]) -> dict:
    """Expected AP under uniform orderings inside exact-score groups, analytically.

    For a group of n documents/m positives, after a documents/b positives,
    E[I_j * positives_through_j] = (m/n) * (b+1+(j-1)*(m-1)/(n-1)).
    Sum over ranks a+j using exact rational arithmetic, then divide by |R+|.
    """
    a = b = boundaries = 0
    total = Fraction()
    for _, rows in groupby(ranking, key=lambda row: row["score"]):
        group = list(rows)
        n = len(group)
        m = sum(row["document_id"] in positive for row in group)
        boundaries += int(0 < m < n)
        if m:
            if n == 1:
                total += Fraction(b + 1, a + 1)
            else:
                harmonic = sum((Fraction(1, a + j) for j in range(1, n + 1)), Fraction())
                total += Fraction(m, n) * (
                    (b + 1) * harmonic + Fraction(m - 1, n - 1) * (n - (a + 1) * harmonic)
                )
        a += n
        b += m
    # With no mixed-class ties the label sequence is invariant. Preserve the
    # ordinary AP's identical float representation as well as its value.
    expected = (
        (float(total / len(positive)) if boundaries else average_precision(ranking, positive))
        if positive
        else None
    )
    return {"tied_boundary_groups": boundaries, "ap_tie_aware": expected}


def metrics(ranking: list[dict], reference: dict, cutoffs: list[int]) -> dict:
    """Condense a saved ranking and apply the frozen recoverability metrics."""
    positive, non_positive = set(reference["positive"]), set(reference["non_positive"])
    judged = positive | non_positive
    condensed = [r for r in ranking if r["document_id"] in judged]
    keys = [
        "ap",
        "ap_tie_aware",
        "r_precision",
        "roc_auc",
        "random_ap",
        *[m for k in cutoffs for m in (f"p_at_{k}", f"r_at_{k}")],
    ]
    values = dict.fromkeys(keys)
    ties = tie_diagnostics(condensed, positive)
    if reference["evaluable"]:
        values["random_ap"] = expected_random_ap(len(judged), len(positive))
        values["ap"] = average_precision(condensed, positive)
        values["ap_tie_aware"] = ties["ap_tie_aware"]
        values["r_precision"] = sum(
            r["document_id"] in positive for r in condensed[: len(positive)]
        ) / len(positive)
        scores = {r["document_id"]: r["score"] for r in condensed}
        values["roc_auc"] = math.fsum(
            (scores[p] > scores[n]) + 0.5 * (scores[p] == scores[n])
            for p in ids(list(positive))
            for n in ids(list(non_positive))
        ) / (len(positive) * len(non_positive))
        for k in cutoffs:
            effective = min(k, len(condensed))
            hits = sum(r["document_id"] in positive for r in condensed[:effective])
            values[f"p_at_{k}"], values[f"r_at_{k}"] = hits / effective, hits / len(positive)
    values["prevalence"] = len(positive) / len(judged) if judged else None
    return {
        "metrics": values,
        "tied_boundary_groups": ties["tied_boundary_groups"],
        "condensed_document_ids": [r["document_id"] for r in condensed],
        "effective_cutoffs": {str(k): min(k, len(condensed)) for k in cutoffs},
        "na_reason": None if reference["evaluable"] else "not_evaluable",
    }


def contrast_metrics(
    ranking: list[dict], intended: dict, counterpart: dict, cutoffs: list[int]
) -> dict:
    """Retain the existing contrast calculation for private callers that request it."""
    joint = set(intended["judged"]) & set(counterpart["judged"])
    positive = set(intended["positive"]) & joint
    counterpart_only = set(counterpart["positive"]) & set(intended["non_positive"]) & joint
    both = set(intended["positive"]) & set(counterpart["positive"]) & joint
    condensed = [r for r in ranking if r["document_id"] in joint]
    discriminating = [r for r in condensed if r["document_id"] in positive | counterpart_only]
    confusion = {}
    for k in cutoffs:
        top = condensed[:k]
        confusion[str(k)] = {
            "counterpart_only_count": sum(r["document_id"] in counterpart_only for r in top),
            "effective_k": len(top),
            "rate": (sum(r["document_id"] in counterpart_only for r in top) / len(top))
            if top
            else None,
        }
    return {
        "joint_document_ids": ids(list(joint)),
        "joint_count": len(joint),
        "counterpart_only_document_ids": ids(list(counterpart_only)),
        "both_positive_document_ids": ids(list(both)),
        "role_confusion": confusion,
        "role_discrimination_ap": average_precision(discriminating, positive)
        if positive and counterpart_only
        else None,
        "ap_na_reason": None
        if positive and counterpart_only
        else "no_intended_or_counterpart_only_class",
    }


def validate_ranking_run(run: dict, freeze: dict, variants: dict, config_pin: dict,
                         variants_pin: dict, freeze_sha256: str) -> None:
    """Check saved rankings against already verified input identities."""
    if run.get("kind") not in {"bm25", "dense"}:
        raise ValueError(
            "Only lexical and dense rankings are scored; faceted assignments are the reference"
        )
    bound(run, run["kind"], freeze_sha256, freeze)
    if run["kind"] == "dense" and run.get("model_role") not in {"primary", "sensitivity"}:
        raise ValueError("Unknown dense model role")
    if run["inputs"].get("config") != config_pin or run["inputs"].get("variants") != variants_pin:
        raise ValueError("Ranking config or query-variant pin differs")
    expected = [(v["term"], v["variant_id"]) for v in variants["variants"]]
    if [(r["term"], r["variant_id"]) for r in run["queries"]] != expected:
        raise ValueError("Rankings must retain all variants in frozen inventory order")
    for row in run["queries"]:
        planned = scope(freeze, row["term"])
        if row["scope"] != planned or ids([r["document_id"] for r in row["ranking"]]) != planned:
            raise ValueError("Ranking must cover its whole concept scope")
        if any(
            type(r["score"]) not in (int, float) or not math.isfinite(r["score"])
            for r in row["ranking"]
        ):
            raise ValueError("Invalid or nonfinite score")
        if row["ranking"] != sorted(
            row["ranking"], key=lambda r: (-r["score"], document_id(r["document_id"]))
        ):
            raise ValueError("Ranking violates score order or numeric tie-break")


def counts(concepts: list[dict]) -> dict:
    """Count the existing reference classes, exclusions and coverage."""
    planned = sum(c["counts"]["planned"] for c in concepts)
    agreed = sum(c["counts"]["agreed"] for c in concepts)
    return {
        "inventory_concepts": len(concepts),
        "evaluable_concepts": sum(c["evaluable"] for c in concepts),
        "planned": planned,
        "agreed": agreed,
        "coverage": agreed / planned if planned else None,
        "positives": sum(len(c["positive"]) for c in concepts),
        "consensus_non_candidates": sum(len(c["non_positive"]) for c in concepts),
        "excluded": {r: sum(c["counts"]["excluded"][r] for c in concepts) for r in EXCLUSIONS},
    }


def _mean(values):
    return math.fsum(values) / len(values) if values else None


def score_runs(freeze: dict, reference: dict, runs: list[dict], variants: dict, settings: dict,
               *, freeze_sha256: str, config_pin: dict, variants_pin: dict) -> dict:
    """Score saved rankings using the frozen reference; no file or provenance writes."""
    output = {}
    output.update(
        schema_version=2,
        settings=settings,
        variant_warnings=variants["warnings"],
        prose_counts=counts(reference["concepts"]),
        not_evaluable_concepts=[c["term"] for c in reference["concepts"] if not c["evaluable"]],
        methods={},
    )
    refs = {c["term"]: c for c in reference["concepts"]}
    metric_keys = [
        "ap",
        "ap_tie_aware",
        "r_precision",
        "roc_auc",
        "random_ap",
        "prevalence",
        *[m for k in settings["cutoffs"] for m in (f"p_at_{k}", f"r_at_{k}")],
    ]
    for run in runs:
        validate_ranking_run(
            run,
            freeze,
            variants,
            config_pin,
            variants_pin,
            freeze_sha256,
        )
        method = run["kind"] + ("-" + run["model_role"] if run["kind"] == "dense" else "")
        if method in output["methods"]:
            raise ValueError("Duplicate method run")
        rows, contrasts, concepts = [], [], []
        for row in run["queries"]:
            ref = refs[row["term"]]
            rows.append(
                {
                    "term": row["term"],
                    "variant_id": row["variant_id"],
                    "facet": ref["facet"],
                    "evaluable": ref["evaluable"],
                    "counts": ref["counts"],
                    **metrics(row["ranking"], ref, settings["cutoffs"]),
                }
            )
            for pair in freeze["role_contrasts"]:
                if pair["intended"] == row["term"]:
                    contrasts.append(
                        {
                            **pair,
                            "variant_id": row["variant_id"],
                            **contrast_metrics(
                                row["ranking"], ref, refs[pair["counterpart"]], settings["cutoffs"]
                            ),
                        }
                    )
        for c in reference["concepts"]:
            selected = [r for r in rows if r["term"] == c["term"]]
            aggregate = {}
            for key in metric_keys:
                values = [
                    r["metrics"][key]
                    for r in selected
                    if r["evaluable"] and r["metrics"][key] is not None
                ]
                aggregate[key] = {
                    "mean": _mean(values),
                    "min": min(values) if values else None,
                    "max": max(values) if values else None,
                    "variant_count": len(values),
                }
            concepts.append(
                {
                    "term": c["term"],
                    "facet": c["facet"],
                    "evaluable": c["evaluable"],
                    "variant_ids": [r["variant_id"] for r in selected],
                    "metrics": aggregate,
                }
            )

        def group(refs_in_group):
            terms = {c["term"] for c in refs_in_group}
            contributing = [c for c in concepts if c["term"] in terms and c["evaluable"]]
            return {
                **counts(refs_in_group),
                "contributing_concepts": [c["term"] for c in contributing],
                "variant_count": sum(len(c["variant_ids"]) for c in contributing),
                "metrics": {
                    key: _mean([c["metrics"][key]["mean"] for c in contributing])
                    for key in metric_keys
                },
            }

        facets = [
            {**f, **group([c for c in reference["concepts"] if c["facet"] == f["facet"]])}
            for f in settings["facet_order"]
        ]
        output["methods"][method] = {
            "variants": rows,
            "concepts": concepts,
            "facets": facets,
            "overall": group(reference["concepts"]),
            "role_contrasts": contrasts,
        }
    return output


def _number(value):
    return "" if value is None else format(value, ".12g")



def result_rows(reference: dict, variants: dict, settings: dict, methods: dict) -> tuple:
    """Build the original query and facet CSV rows without writing artifacts."""
    refs = {c["term"]: c for c in reference["concepts"]}
    metric_names = [
        "ap",
        "ap_tie_aware",
        "r_precision",
        "roc_auc",
        "random_ap",
        "prevalence",
        *[m for k in settings["cutoffs"] for m in (f"p_at_{k}", f"r_at_{k}")],
    ]
    header = [
        "facet",
        "method",
        "delivered",
        "evaluable_concepts",
        "inventory_concepts",
        "agreed",
        "planned",
        "positives",
        "contributing_variants",
        *metric_names,
        "na_reason",
    ]
    summary = []
    groups = [
        {**f, **counts([c for c in reference["concepts"] if c["facet"] == f["facet"]])}
        for f in settings["facet_order"]
    ]
    groups = [g for g in groups if g["evaluable_concepts"]]
    groups.append({"facet": "Overall", "label": "Overall", **counts(reference["concepts"])})
    for group in groups:
        for key, label in METHODS:
            method = methods.get(key)
            data = (
                (
                    method["overall"]
                    if group["facet"] == "Overall"
                    else next(f for f in method["facets"] if f["facet"] == group["facet"])
                )
                if method
                else None
            )
            summary.append(
                {
                    "facet": group["facet"],
                    "method": label,
                    "delivered": str(data is not None).lower(),
                    **{
                        k: group[k]
                        for k in (
                            "evaluable_concepts",
                            "inventory_concepts",
                            "agreed",
                            "planned",
                            "positives",
                        )
                    },
                    "contributing_variants": data["variant_count"] if data else 0,
                    **{m: _number(data["metrics"][m]) if data else "" for m in metric_names},
                    "na_reason": "" if data else "not_delivered",
                }
            )
    concept_header = [
        "term",
        "facet",
        "variant_id",
        "method",
        "delivered",
        "evaluable",
        "planned",
        "agreed",
        "positive",
        "non_positive",
        *EXCLUSIONS,
        "coverage",
        "tied_boundary_groups",
        *metric_names,
        "na_reason",
    ]
    concept_rows = []
    for v in variants["variants"]:
        c = refs[v["term"]]
        for key, label in METHODS:
            method = methods.get(key)
            row = (
                next(r for r in method["variants"] if r["variant_id"] == v["variant_id"])
                if method
                else None
            )
            n = c["counts"]
            concept_rows.append(
                {
                    "term": v["term"],
                    "facet": c["facet"],
                    "variant_id": v["variant_id"],
                    "method": label,
                    "delivered": str(row is not None).lower(),
                    "evaluable": str(c["evaluable"]).lower(),
                    **{k: n[k] for k in ("planned", "agreed", "positive", "non_positive")},
                    **n["excluded"],
                    "coverage": _number(n["agreed"] / n["planned"] if n["planned"] else None),
                    "tied_boundary_groups": row["tied_boundary_groups"] if row else "",
                    **{m: _number(row["metrics"][m]) if row else "" for m in metric_names},
                    "na_reason": (row["na_reason"] or "") if row else "not_delivered",
                }
            )
    return header, summary, concept_header, concept_rows, groups
