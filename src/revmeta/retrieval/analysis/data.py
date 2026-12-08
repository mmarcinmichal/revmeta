"""Read repository-tree inputs verified against the analysis run receipt."""

from __future__ import annotations

import io
import json
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

import pandas as pd

from ..io import sha256

EXPERIMENT = "resources/retrieval/experiments/RET-001-collection"
PILOT = "resources/retrieval/experiments/RET-013-scale97-pilot"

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


def _tree_reader(root: Path):
    """Use the published run receipt as the single input-hash authority."""
    root = Path(root).resolve()
    receipt = json.loads((root / EXPERIMENT / "analysis/report/run.receipt.json").read_bytes())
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
        if pin["path"] != f"{PILOT}/profiles/series-{series}.json":
            raise ValueError("Analysis requires the pinned RET-013 Stage A exports")
        exports[series] = json.loads(verified(pin["path"], pin["sha256"]))
    names = sorted(
        PurePosixPath(name).relative_to(EXPERIMENT).as_posix()
        for name in receipt["inputs"]
        if PurePosixPath(name).parent == PurePosixPath(EXPERIMENT) / "runs"
        and name.endswith(".json")
    )
    registry, variants = {}, {}
    if report:
        registry_pin = freeze["accepted_scientific_lock"]["registry"]
        registry = json.loads(verified(registry_pin["path"], registry_pin["sha256"]))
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
    )


def load_report_inputs(root: Path) -> AnalysisInputs:
    """Read frozen tree inputs once; never reload generated tables or images."""
    return load_inputs(root, report=True)
