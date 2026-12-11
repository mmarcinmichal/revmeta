"""Small pinned-input and receipt helpers shared by the retrieval commands."""
from __future__ import annotations

import csv
import io
import hashlib
import json
import re
import subprocess
from pathlib import Path



def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_json(path: Path) -> dict:
    value = json.loads(path.read_bytes())
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object: {path}")
    return value


def write_json(path: Path, value: dict) -> None:
    """New artifacts only; deterministic UTF-8/LF, no time-dependent fields."""
    data = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True,
                       allow_nan=False) + "\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)


def document_id(value: str) -> int:
    if not isinstance(value, str) or not re.fullmatch(r"[1-9][0-9]*", value):
        raise ValueError(f"Expected a canonical numbered document ID: {value!r}")
    return int(value)


def ids(values: list[str]) -> list[str]:
    if not isinstance(values, list):
        raise ValueError("Expected a list of document IDs")
    ordered = sorted(values, key=document_id)
    if len(set(ordered)) != len(ordered):
        raise ValueError("Duplicate document IDs")
    return ordered


def commit_sha(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("An exact 40-character code/freeze/registration commit is required")
    return value


def file_pin(path: Path, root: Path) -> dict:
    return {"path": path.resolve().relative_to(root.resolve()).as_posix(),
            "sha256": sha256(path.read_bytes())}


def verify_pin(pin: dict, root: Path, *, git_blob: str | None = None) -> Path:
    """Verify checkout bytes or an explicit historical blob; return its logical path."""
    path = (root / pin["path"]).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Pinned input must be inside the repository root")
    if git_blob is None:
        raw = path.read_bytes()
    else:
        if not isinstance(git_blob, str) or not re.fullmatch(r"[0-9a-f]{40}", git_blob):
            raise ValueError("An exact historical Git blob is required")
        result = subprocess.run(["git", "cat-file", "blob", git_blob], cwd=root, capture_output=True)
        if result.returncode:
            raise ValueError(f"Historical source blob unavailable: {pin['path']}")
        raw = result.stdout
    if sha256(raw) != pin["sha256"]:
        raise ValueError(f"Source SHA-256 mismatch: {pin['path']}")
    return path


def documents(entries: list[dict], root: Path) -> dict[str, dict]:
    from revmeta.paths import EVIDENCE_PUBLICATIONS_REL

    if not isinstance(entries, list) or not entries:
        raise ValueError("A nonempty pinned document list is required")
    result = {}
    for entry in entries:
        doc = entry["document_id"]
        document_id(doc)
        expected = (EVIDENCE_PUBLICATIONS_REL / f"{doc}.pdf").as_posix()
        if entry["path"] != expected or doc in result:
            raise ValueError("Duplicate ID or PDF outside the single numbered corpus")
        verify_pin(entry, root)
        result[doc] = entry
    return result


def load_freeze(path: Path, root: Path) -> dict:
    """Recorded owner acceptance is a scientific gate, not authentication."""
    freeze = read_json(path)
    if (freeze.get("status") != "ACCEPTED" or freeze.get("frozen") is not True
            or not freeze.get("owner_acceptance")):
        raise ValueError("RET-001 must be accepted and frozen before any retrieval run")
    commit_sha(freeze.get("freeze_commit"))
    if not freeze.get("selection_rationale"):
        raise ValueError("The frozen selection rationale is missing")
    selected = documents(freeze.get("selected_documents"), root)
    lock = freeze.get("accepted_scientific_lock")
    if not isinstance(lock, dict) or not lock.get("vocabulary_version"):
        raise ValueError("Accepted vocabulary, Codebook and contract pins are required")
    for name in ("registry", "codebook", "contract"):
        pin = lock.get(name)
        if not isinstance(pin, dict) or not pin.get("revision"):
            raise ValueError(f"Missing accepted {name} revision/pin")
        verify_pin(pin, root)
    queries = freeze.get("queries")
    scopes = freeze.get("query_scope_document_ids")
    if not isinstance(queries, list) or not queries or not isinstance(scopes, dict):
        raise ValueError("Accepted queries and explicit scopes are required")
    query_ids = [q["query_id"] for q in queries]
    if len(set(query_ids)) != len(query_ids) or set(scopes) != set(query_ids):
        raise ValueError("Query IDs/scopes must match without duplicates")
    for query in queries:
        terms = query.get("all_of")
        if (query.get("status") != "ACCEPTED" or not query.get("natural_language")
                or not isinstance(terms, list) or not terms
                or not all(isinstance(t, str) and t for t in terms)
                or len(set(terms)) != len(terms)):
            raise ValueError("Each information need/conjunction must be accepted")
        if not set(ids(scopes[query["query_id"]])) <= selected.keys():
            raise ValueError("Query scope is outside the selected collection")
    policy = freeze.get("proposed_comparison_policy", {})
    cutoff = policy.get("ranked_cutoff", {})
    if (policy.get("status") != "ACCEPTED" or cutoff.get("type") != "fixed_k"
            or type(cutoff.get("k")) is not int or cutoff["k"] <= 0
            or cutoff.get("tie_break") != "numeric_document_id_ascending"
            or cutoff.get("when_scope_smaller_than_k") != "use_all_documents_in_scope"
            or policy.get("faceted_return") != "complete_conjunctive_set_in_the_same_query_scope"
            or policy.get("empty_faceted_set") != {
                "returned_count": 0, "precision": None,
                "precision_reason": "empty_retrieved_set",
                "recall_when_strict_positives_exist": 0}
            or policy.get("zero_strict_positive_query") != {
                "recall": None, "reason": "no_strict_positives", "retain_query_in_report": True}):
        raise ValueError("Unsupported or unaccepted RET-001 comparison policy")
    return freeze


def load_config(path: Path, freeze: dict) -> dict:
    config = read_json(path)
    if config.get("status") != "ACCEPTED":
        raise ValueError("The retrieval config must be accepted and pre-registered")
    commit_sha(config.get("registration_commit"))
    if config.get("freeze_commit") != freeze["freeze_commit"]:
        raise ValueError("Config is not registered for this freeze")
    return config


def receipt(kind: str, code_commit: str, freeze_path: Path, freeze: dict,
            inputs: dict[str, Path], root: Path) -> dict:
    return {"kind": kind, "code_commit": commit_sha(code_commit),
            "freeze": file_pin(freeze_path, root), "freeze_commit": freeze["freeze_commit"],
            "scientific_lock": freeze["accepted_scientific_lock"],
            "inputs": {name: file_pin(path, root) for name, path in inputs.items()}}


def csv_bytes(header: list[str], rows: list[dict]) -> bytes:
    """Serialize retrieval and analysis rows with the existing deterministic CSV format."""
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, header, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue().encode("utf-8")
