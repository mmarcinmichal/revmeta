"""Q10 data preparation only: condense saved rankings and attach frozen labels."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from ..io import commit_sha, sha256, write_json
from ..metrics import METHODS
from ..io import csv_bytes as _csv
from .data import AnalysisInputs

COLUMNS = [
    "term",
    "facet",
    "variant_id",
    "method",
    "evaluable",
    "document_id",
    "judged_rank",
    "judged_count",
    "pilot_stratum",
    "reference_class",
]


def judged_ranks(inputs: AnalysisInputs) -> pd.DataFrame:
    """One row per saved concept/variant/method/judged-document combination."""
    strata = []
    for series in ("A", "B"):
        strata.append(
            {
                (r["term"], r["document_id"]): r["pilot_stratum"]
                for r in inputs.exports[series]["records"]
            }
        )
    if strata[0] != strata[1]:
        raise ValueError("Stage A exports disagree on planned pilot strata")
    refs = {c["term"]: c for c in inputs.reference["concepts"]}
    rows = []
    for key, label in METHODS:
        run = inputs.runs[f"{key}.json"]
        for query in run["queries"]:
            ref = refs[query["term"]]
            judged = set(ref["judged"])
            positives = set(ref["positive"])
            condensed = [r for r in query["ranking"] if r["document_id"] in judged]
            for rank, row in enumerate(condensed, 1):
                document = row["document_id"]
                stratum = strata[0][query["term"], document]
                if stratum not in {"matched", "boundary", "contrast"}:
                    raise ValueError("Unknown planned pilot stratum")
                rows.append(
                    {
                        "term": query["term"],
                        "facet": ref["facet"],
                        "variant_id": query["variant_id"],
                        "method": label,
                        "evaluable": ref["evaluable"],
                        "document_id": document,
                        "judged_rank": rank,
                        "judged_count": len(judged),
                        "pilot_stratum": stratum,
                        "reference_class": "positive"
                        if document in positives
                        else "non_positive",
                    }
                )
    return pd.DataFrame.from_records(rows, columns=COLUMNS)


def write_judged_ranks(inputs: AnalysisInputs, out: Path, *, code_commit: str) -> dict:
    """Write new deterministic CSV and receipt; never modify a source artifact."""
    code = commit_sha(code_commit)
    frame = judged_ranks(inputs)
    rows = frame.to_dict("records")
    for row in rows:
        row["evaluable"] = str(row["evaluable"]).lower()
    data = _csv(COLUMNS, rows)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("xb") as stream:
        stream.write(data)
    receipt = {
        "kind": "judged-ranks",
        "code_commit": code,
        "source_commit": inputs.source_commit,
        "inputs": dict(sorted(inputs.input_sha256.items())),
        "output": {"file": out.name, "sha256": sha256(data), "rows": len(frame)},
        "unit": "concept x variant x method x judged document",
        "statistical_tests_run": False,
    }
    write_json(out.with_suffix(".receipt.json"), receipt)
    return receipt
