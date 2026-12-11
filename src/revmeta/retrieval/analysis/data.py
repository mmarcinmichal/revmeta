"""Read repository-tree inputs verified against the analysis run receipt."""

from __future__ import annotations

import io
import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

import pandas as pd

from ..io import sha256, csv_bytes

ANALYSIS = "resources/retrieval/analysis/recoverability"
DATA = f"{ANALYSIS}/data"
EXPERIMENT = f"{DATA}/experiment"
PROFILES = f"{DATA}/profiles"
VOCABULARY = f"{DATA}/vocabulary"
# data/ holds byte-identical copies of the receipt-pinned inputs. Paths recorded
# inside freeze.json name the private originals; they are matched, never read.
ORIGINALS = {
    f"{EXPERIMENT}/": "resources/retrieval/experiments/RET-001-collection/",
    f"{PROFILES}/": "resources/retrieval/experiments/RET-013-scale97-pilot/profiles/",
    f"{VOCABULARY}/": "resources/vocabulary/inputs/",
}


def original_path(path: str) -> str:
    """Name the private record a data/ copy was taken from."""
    for copy, source in ORIGINALS.items():
        if path.startswith(copy):
            return source + path[len(copy):]
    raise ValueError(f"Not an analysis data copy: {path}")
TABLE_FILES = {
    "s06-term-recoverability": "concept-results.csv",
    "s07-summary": "method-tests.csv",
    "s05b-friedman": "wording-tests.csv",
    "s05d-formulation-ci": "wording-means.csv",
    "s04c-matched-fate": "non-evaluable-concepts.csv",
    "s09-facets": "facets.csv",
}

DATA_DICTIONARY = {
    "term": "Frozen concept CURIE; document-concept pairs are scoped by the reference.",
    "facet": "Frozen facet identifier.",
    "variant_id": "Frozen query formulation identifier; not a separate concept.",
    "method": "BM25, Embeddings (Qwen3), or Embeddings (sensitivity, bge-m3).",
    "delivered": "Whether the method artifact was delivered.",
    "evaluable": "Both agreed reference classes are present for the concept.",
    "evaluable_concepts": "Number of evaluable concepts in the summary group.",
    "inventory_concepts": "All frozen inventory concepts in the summary group.",
    "planned": "Planned document-concept pairs; not multiplied by variants.",
    "agreed": "Judged pairs retained by the two-series reference rule.",
    "positive": "Agreed-positive count in the concept scope.",
    "non_positive": "Consensus non-candidate count in the concept scope.",
    "positives": "Agreed-positive count summed over the summary group.",
    "contributing_variants": "Number of variants contributing to the summary group.",
    "missing / rejected / unresolved / discordant": "Mutually exclusive reference exclusions.",
    "coverage": "Agreed pairs divided by planned pairs.",
    "tied_boundary_groups": "Exact-score groups containing both reference classes.",
    "ap / ap_tie_aware / r_precision / roc_auc": "Previously computed metrics; no recomputation here.",
    "random_ap": "Previously computed exact expected random-ranking AP.",
    "prevalence": "Agreed positives divided by judged pairs; not random AP.",
    "na_reason": "Recorded reason for an unavailable metric; never converted to zero.",
    "document_id": "Canonical numbered document ID, retained as text.",
    "judged_rank": "One-based rank after removing every document outside the concept's judged set.",
    "judged_count": "Size of that concept's judged set.",
    "pilot_stratum": "Original planned matched / boundary / contrast label from both Stage A exports.",
    "reference_class": "Existing technical state: positive or non_positive.",
}


@dataclass
class AnalysisInputs:
    source_commit: str
    concepts: pd.DataFrame
    summary: pd.DataFrame
    recoverability: dict
    reference: dict
    runs: dict[str, dict]
    exports: dict[str, dict]
    input_sha256: dict[str, str]
    freeze: dict = field(default_factory=dict)
    registry: dict = field(default_factory=dict)
    variants: dict = field(default_factory=dict)
    judged: pd.DataFrame | None = None
    tables: dict = field(default_factory=dict)
    facts: dict = field(default_factory=dict)


def _tree_reader(root: Path):
    """Use the published run receipt as the single input-hash authority."""
    root = Path(root).resolve()
    receipt = json.loads((root / ANALYSIS / "run.receipt.json").read_bytes())
    pins = {}

    def verified(path, expected=None):
        if path not in receipt["inputs"]:
            raise ValueError(f"Input missing from run receipt: {path}")
        pinned = receipt["inputs"][path]
        if expected is not None and expected != pinned:
            raise ValueError(f"Freeze and run receipt SHA-256 mismatch: {path}")
        target = (root / path).resolve()
        if not target.is_relative_to(root):
            raise ValueError(f"Input must be inside the repository tree: {path}")
        data = target.read_bytes()
        if sha256(data) != pinned:
            raise ValueError(f"Input SHA-256 mismatch: {path}")
        pins[path] = pinned
        return data

    def indexed(name):
        return verified(f"{EXPERIMENT}/{name}")

    return receipt, indexed, verified, pins


def load_inputs(root: Path, *, report: bool = False) -> AnalysisInputs:
    """Read only receipt-pinned files, without Git or private-history access."""
    receipt, indexed, verified, pins = _tree_reader(root)
    freeze = json.loads(indexed("inputs/freeze.json"))
    exports = {}
    for series in ("A", "B"):
        pin = freeze["profile_exports"][series]
        path = f"{PROFILES}/series-{series}.json"
        if pin["path"] != original_path(path):
            raise ValueError("Analysis requires the pinned RET-013 Stage A exports")
        exports[series] = json.loads(verified(path, pin["sha256"]))
    names = sorted(
        PurePosixPath(name).relative_to(EXPERIMENT).as_posix()
        for name in receipt["inputs"]
        if PurePosixPath(name).parent == PurePosixPath(EXPERIMENT) / "runs"
        and name.endswith(".json")
    )
    registry, variants = {}, {}
    if report:
        registry_pin = freeze["accepted_scientific_lock"]["registry"]
        path = f"{VOCABULARY}/registry.json"
        if registry_pin["path"] != original_path(path):
            raise ValueError("Analysis requires the pinned vocabulary registry")
        registry_bytes = verified(path, registry_pin["sha256"])
        blob = hashlib.sha1(b"blob " + str(len(registry_bytes)).encode("ascii") + b"\0" + registry_bytes).hexdigest()
        if blob != registry_pin["revision"]:
            raise ValueError("Vocabulary copy differs from its recorded source Git blob")
        registry = json.loads(registry_bytes)
        variants = json.loads(indexed("inputs/query-variants.json"))
        names = [
            name
            for name in names
            if PurePosixPath(name).name
            in {"bm25.json", "dense-primary.json", "dense-sensitivity.json"}
        ]
    return AnalysisInputs(
        source_commit=receipt["source_commit"],
        concepts=pd.read_csv(io.BytesIO(indexed("tables/recoverability-concepts.csv"))),
        summary=pd.read_csv(io.BytesIO(indexed("tables/recoverability-results.csv"))),
        recoverability=json.loads(indexed("results/recoverability.json")),
        reference=json.loads(indexed("reference/reference.json")),
        runs={PurePosixPath(name).name: json.loads(indexed(name)) for name in names},
        exports=exports,
        input_sha256=pins,
        freeze=freeze,
        registry=registry,
        variants=variants,
        facts=receipt.get("facts", {}),
    )


def load_report_inputs(root: Path) -> AnalysisInputs:
    """Read frozen tree inputs once; never reload generated tables or images."""
    return load_inputs(root, report=True)


def rows_frame(header: list[str], rows: list[dict]) -> pd.DataFrame:
    """Use the original CSV serialization and pandas types, entirely in memory."""
    return pd.read_csv(io.BytesIO(csv_bytes(header, rows)))


def load_checkpoints(root: Path, names: tuple[str, ...]) -> dict[str, pd.DataFrame]:
    """Read independent lean checkpoints using the unchanged process-cell names.

    Removed display tables are views of the six persisted CSVs. Judged positions
    come from the frozen scoring artifact's condensed IDs, not the current runs.
    None of these expected frames uses the notebook's reproduced values.
    """
    from .report_tables import MODEL_IDS, METHODS, WORDINGS, VARIANTS
    from .judged_ranks import COLUMNS

    root = Path(root).resolve()
    out = root / ANALYSIS
    receipt, _, verified, _ = _tree_reader(root)
    result = {}
    for name, filename in TABLE_FILES.items():
        path = out / "tables" / filename
        data = path.read_bytes()
        if sha256(data) != receipt["outputs"]["tables/" + filename]["sha256"]:
            raise ValueError(f"Checkpoint SHA-256 mismatch: {name}")
        result[name] = pd.read_csv(io.BytesIO(data))
    terms = result["s06-term-recoverability"]
    positions = terms[["facet", "term", "model"]].copy()
    triples = terms.positions.str.strip("()").str.split(",")
    for i, query in enumerate(VARIANTS):
        positions[query] = triples.str[i].astype(int)
    positions["stable"] = positions[list(VARIANTS)].nunique(axis=1).eq(1)
    result["s05a-positive-positions"] = positions
    result["s05a-stable-counts"] = positions.groupby("model").agg(
        terms=("term", "size"), stable_terms=("stable", "sum")
    ).reset_index()
    result["s06-criterion-counts"] = terms.groupby("model").agg(
        terms=("term", "size"), Strict=("strict_3_of_3", "sum"),
        Lenient=("lenient_2_of_3", "sum"), Definition_only=("definition_only_q1", "sum")
    ).reset_index()
    ids = dict(zip(METHODS, MODEL_IDS))
    suffixes = dict(zip(WORDINGS, VARIANTS))
    counts = terms.groupby("model").size()
    result["s05c-formulation-means"] = pd.DataFrame([
        {"model": ids[r.method], "query": suffixes[r.wording],
         "variant_type": VARIANTS[suffixes[r.wording]], "terms": int(counts[ids[r.method]]),
         "mean_ap": r.mean_ap}
        for r in result["s05d-formulation-ci"].itertuples()
    ])
    summary = result["s07-summary"]
    document_columns = {
        "model": "model", "document_n": "n", "document_nonzero_n": "nonzero_n",
        "document_statistic": "statistic", "document_method_requested": "method_requested",
        "document_method_used": "method_used", "cluster_mean_difference": "mean_difference",
        "cluster_ci_lower": "ci_lower", "cluster_ci_upper": "ci_upper",
        "document_p": "p", "document_holm_p": "holm_p",
    }
    result["s07-dependence-check"] = summary[list(document_columns)].rename(columns=document_columns)
    if "judged-ranks" in names:
        reference = json.loads(verified(EXPERIMENT + "/reference/reference.json"))
        scored = json.loads(verified(EXPERIMENT + "/results/recoverability.json"))
        export = json.loads(verified(PROFILES + "/series-A.json"))
        refs = {c["term"]: c for c in reference["concepts"]}
        strata = {(r["term"], r["document_id"]): r["pilot_stratum"] for r in export["records"]}
        labels = {"bm25": "BM25", "dense-primary": "Embeddings", "dense-sensitivity": "Embeddings (sensitivity)"}
        rows = []
        for method, data in scored["methods"].items():
            for query in data["variants"]:
                ref = refs[query["term"]]
                for rank, document in enumerate(query["condensed_document_ids"], 1):
                    rows.append({"term": query["term"], "facet": ref["facet"],
                                 "variant_id": query["variant_id"], "method": labels[method],
                                 "evaluable": ref["evaluable"], "document_id": document,
                                 "judged_rank": rank, "judged_count": len(ref["judged"]),
                                 "pilot_stratum": strata[query["term"], document],
                                 "reference_class": "positive" if document in ref["positive"] else "non_positive"})
        result["judged-ranks"] = pd.DataFrame(rows, columns=COLUMNS)
    return {name: result[name] for name in names}
