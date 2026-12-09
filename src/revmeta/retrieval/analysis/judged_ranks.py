"""Q10 data preparation only: condense saved rankings and attach frozen labels."""

from __future__ import annotations

import pandas as pd

from ..metrics import METHODS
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
