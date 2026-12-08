"""Synthetic file pins and analysis-only checks; no private history or model calls."""

import copy
import json
import os
import re
from pathlib import Path
import subprocess
import sys

import pytest

pd = pytest.importorskip("pandas")
for dependency in ("scipy", "matplotlib", "nbformat", "nbclient", "nbconvert", "jinja2"):
    pytest.importorskip(dependency)

from revmeta.retrieval.analysis import load_inputs, judged_ranks, write_judged_ranks
from revmeta.retrieval.analysis.data import EXPERIMENT, PILOT
from revmeta.retrieval.io import sha256


def put(root, name, value):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (
        value
        if isinstance(value, bytes)
        else (json.dumps(value, sort_keys=True) + "\n").encode()
    )
    path.write_bytes(data)
    return sha256(data)


def commit(root):
    subprocess.check_call(["git", "add", "."], cwd=root, stdout=subprocess.DEVNULL)
    subprocess.check_call(
        [
            "git",
            "-c",
            "user.name=Synthetic",
            "-c",
            "user.email=synthetic@example.invalid",
            "commit",
            "-qm",
            "synthetic inputs [skip ci]",
        ],
        cwd=root,
    )


@pytest.fixture
def snapshot(tmp_path):
    a, b = "syn:concept.A", "syn:concept.B"
    reference = {
        "concepts": [
            {
                "term": a,
                "facet": "facet",
                "evaluable": True,
                "positive": ["1"],
                "non_positive": ["2", "3"],
                "judged": ["1", "2", "3"],
            },
            {
                "term": b,
                "facet": "facet",
                "evaluable": False,
                "positive": [],
                "non_positive": ["1", "3"],
                "judged": ["1", "3"],
            },
        ]
    }
    records = [
        {"term": a, "document_id": doc, "pilot_stratum": stratum}
        for doc, stratum in [
            ("1", "matched"),
            ("2", "boundary"),
            ("3", "contrast"),
            ("4", "boundary"),
        ]
    ] + [
        {"term": b, "document_id": "1", "pilot_stratum": "boundary"},
        {"term": b, "document_id": "3", "pilot_stratum": "contrast"},
    ]
    exports = {}
    for series in ("A", "B"):
        name = f"{PILOT}/profiles/series-{series}.json"
        exports[series] = {
            "path": name,
            "sha256": put(tmp_path, name, {"records": records}),
        }
    values = {
        "inputs/freeze.json": {"profile_exports": exports},
        "reference/reference.json": reference,
        "results/recoverability.json": {"methods": {}},
        "tables/recoverability-concepts.csv": b"term,method,evaluable,ap\nsyn:concept.A,BM25,true,0.5\nsyn:concept.B,BM25,false,\n",
        "tables/recoverability-results.csv": b"facet,method,ap\nOverall,BM25,0.5\n",
        "runs/dense-primary.queries.json": {
            "kind": "dense-queries",
            "query_ids": ["a.q1", "a.q2", "b.q1"],
        },
    }
    for name in ("bm25", "dense-primary", "dense-sensitivity"):

        def ranking(order):
            return [
                {"document_id": doc, "score": 10 - rank}
                for rank, doc in enumerate(order)
            ]

        values[f"runs/{name}.json"] = {
            "kind": "bm25" if name == "bm25" else "dense",
            "queries": [
                {
                    "term": a,
                    "variant_id": "a.q1",
                    "ranking": ranking(["4", "3", "1", "2"]),
                },
                {
                    "term": a,
                    "variant_id": "a.q2",
                    "ranking": ranking(["1", "2", "4", "3"]),
                },
                {"term": b, "variant_id": "b.q1", "ranking": ranking(["3", "1"])},
            ],
        }
    index = {
        name: put(tmp_path, f"{EXPERIMENT}/{name}", value)
        for name, value in values.items()
    }
    pins = {f"{EXPERIMENT}/{name}": pin for name, pin in index.items()}
    pins.update({pin["path"]: pin["sha256"] for pin in exports.values()})
    put(tmp_path, f"{EXPERIMENT}/analysis/report/run.receipt.json", {
        "source_commit": "a" * 40, "inputs": pins,
    })
    return tmp_path


def test_loader_reads_receipt_pinned_tree_files_without_git(snapshot):
    assert not (snapshot / ".git").exists()
    original = load_inputs(snapshot)
    assert len(original.concepts) == 2 and len(original.summary) == 1
    assert len(original.runs) == 4 and len(original.exports) == 2
    assert original.concepts["evaluable"].tolist() == [True, False]
    assert pd.isna(original.concepts.loc[1, "ap"])
    assert len(original.input_sha256) == 11
    path = snapshot / EXPERIMENT / "tables/recoverability-concepts.csv"
    repeated = load_inputs(snapshot)
    pd.testing.assert_frame_equal(repeated.concepts, original.concepts)
    assert repeated.input_sha256 == original.input_sha256
    path.write_bytes(b"not a pinned input\n")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_inputs(snapshot)


@pytest.mark.parametrize(
    "name",
    [
        f"{EXPERIMENT}/tables/recoverability-concepts.csv",
        f"{PILOT}/profiles/series-A.json",
    ],
)
def test_loader_rejects_tree_hash_mismatch(snapshot, name):
    path = snapshot / name
    path.write_bytes(path.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_inputs(snapshot)


def test_loader_rejects_input_missing_from_run_receipt(snapshot):
    path = snapshot / EXPERIMENT / "analysis/report/run.receipt.json"
    receipt = json.loads(path.read_bytes())
    del receipt["inputs"][f"{EXPERIMENT}/tables/recoverability-results.csv"]
    put(snapshot, f"{EXPERIMENT}/analysis/report/run.receipt.json", receipt)
    with pytest.raises(ValueError, match="missing from run receipt"):
        load_inputs(snapshot)


def test_judged_ranks_condense_exclusions_preserve_pair_strata_and_repeat_bytes(
    snapshot,
):
    inputs = load_inputs(snapshot)
    frame = judged_ranks(inputs)
    assert len(frame) == 24
    a = frame[
        (frame["term"] == "syn:concept.A")
        & (frame["method"] == "BM25")
        & (frame["variant_id"] == "a.q1")
    ]
    assert a["document_id"].tolist() == ["3", "1", "2"]
    assert a["judged_rank"].tolist() == [1, 2, 3]
    assert a["pilot_stratum"].tolist() == ["contrast", "matched", "boundary"]
    assert a["reference_class"].tolist() == ["non_positive", "positive", "non_positive"]
    assert not (frame["document_id"] == "4").any()
    b = frame[frame["term"] == "syn:concept.B"]
    assert not b["evaluable"].any()
    assert set(b[b["document_id"] == "1"]["pilot_stratum"]) == {"boundary"}
    assert frame.groupby(["method", "evaluable"]).size().tolist() == [2, 6, 2, 6, 2, 6]
    first, second = (
        snapshot / "first/judged-ranks.csv",
        snapshot / "second/judged-ranks.csv",
    )
    receipt = write_judged_ranks(inputs, first, code_commit="a" * 40)
    write_judged_ranks(inputs, second, code_commit="a" * 40)
    assert first.read_bytes() == second.read_bytes()
    assert (
        first.with_suffix(".receipt.json").read_bytes()
        == second.with_suffix(".receipt.json").read_bytes()
    )
    assert receipt["inputs"] == inputs.input_sha256
    assert receipt["output"]["sha256"] == sha256(first.read_bytes())
    assert receipt["statistical_tests_run"] is False


def test_judged_ranks_reject_inconsistent_stratum_instead_of_choosing_a_series(
    snapshot,
):
    inputs = load_inputs(snapshot)
    inputs.exports["B"] = copy.deepcopy(inputs.exports["B"])
    inputs.exports["B"]["records"][0]["pilot_stratum"] = "contrast"
    with pytest.raises(ValueError, match="disagree"):
        judged_ranks(inputs)


def test_matched_fate_uses_only_the_matched_publication_and_existing_reference_classes():
    from types import SimpleNamespace
    from revmeta.retrieval.analysis.report_tables import FATES, matched_fate

    concepts, records = [], []
    for i, (reason, states) in enumerate(
        [
            ("rejected", ("rejected", "positive")),
            ("discordant", ("positive", "non_positive")),
            (None, ("non_positive", "non_positive")),
            ("unresolved", ("unresolved", "positive")),
            (None, ("positive", "positive")),
        ]
    ):
        term, doc = f"syn:facet.T{i}", str(i)
        concepts.append(
            {
                "term": term,
                "facet": "facet",
                "evaluable": False,
                "excluded": [{"document_id": doc, "reason": reason}] if reason else [],
                "positive": [doc] if states == ("positive", "positive") else [],
                "non_positive": [doc]
                if states == ("non_positive", "non_positive")
                else [],
                "not_evaluable_reasons": ["no_consensus_non_candidates"]
                if i == 4
                else ["no_agreed_positives"],
                "series_states": {
                    s: {doc: state} for s, state in zip(("A", "B"), states)
                },
            }
        )
        records.extend(
            [
                {"term": term, "document_id": doc, "pilot_stratum": "matched"},
                {"term": term, "document_id": "99", "pilot_stratum": "boundary"},
            ]
        )
    inputs = SimpleNamespace(
        reference={"concepts": concepts},
        exports={s: {"records": copy.deepcopy(records)} for s in ("A", "B")},
    )
    frame = matched_fate(inputs)
    assert frame.fate.tolist() == list(FATES)
    assert frame.document_id.tolist() == [str(i) for i in range(5)]
    assert frame.series_A_state.tolist() == [
        "rejected",
        "positive",
        "non_positive",
        "unresolved",
        "positive",
    ]
    inputs.exports["B"]["records"][0]["document_id"] = "different"
    with pytest.raises(ValueError, match="one shared matched-stratum"):
        matched_fate(inputs)


@pytest.fixture(scope="module")
def scientific_report_inputs():
    from revmeta.retrieval.analysis.data import load_report_inputs
    from revmeta.retrieval.analysis.report_tables import compute_tables

    inputs = load_report_inputs(Path(__file__).resolve().parents[2])
    return inputs, compute_tables(inputs)


def test_statistics_and_claim_guards(scientific_report_inputs):
    from revmeta.retrieval.analysis.report_tables import claim_guards
    from revmeta.retrieval.analysis.statistics import holm

    inputs, tables = scientific_report_inputs
    claim_guards(inputs, tables)
    assert holm([0.01, 0.03, 0.2]).tolist() == pytest.approx([0.03, 0.06, 0.2])
    assert tables["s05b-friedman"].df.eq(2).all()
    modified = copy.deepcopy(inputs)
    modified.tables["s07-summary"].loc[
        lambda d: d.model.eq("M2"), "cluster_ci_lower"
    ] = 0.01
    with pytest.raises(AssertionError, match="G4"):
        claim_guards(modified, modified.tables)
    assert not any("/analysis/" in path for path in inputs.input_sha256)


def test_report_facts_match_the_committed_run_receipt(scientific_report_inputs):
    from revmeta.retrieval.analysis.report_tables import report_facts

    inputs, tables = scientific_report_inputs
    root = Path(__file__).resolve().parents[2]
    committed = (root / EXPERIMENT / "analysis/report/run.receipt.json").read_bytes()
    expected = json.loads(committed)["facts"]
    actual = report_facts(inputs, tables)
    assert len(actual) == 116
    assert actual == expected


def test_analysis_import_chain_contains_only_analysis_and_pure_retrieval_helpers():
    root = Path(__file__).resolve().parents[2]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root / "src")
    loaded = json.loads(subprocess.check_output(
        [sys.executable, "-c", "import json,sys; import revmeta.retrieval.analysis.report; "
         "print(json.dumps({n:m.__file__ for n,m in sys.modules.items() if n.startswith('revmeta')}))"],
        cwd=root, env=env, text=True,
    ))
    assert set(loaded) == {
        "revmeta", "revmeta.retrieval", "revmeta.retrieval.io", "revmeta.retrieval.metrics",
        "revmeta.retrieval.analysis", "revmeta.retrieval.analysis.data",
        "revmeta.retrieval.analysis.judged_ranks", "revmeta.retrieval.analysis.statistics",
        "revmeta.retrieval.analysis.report_tables", "revmeta.retrieval.analysis.report",
    }
    assert all(Path(path).resolve().is_relative_to(root / "src") for path in loaded.values())


def test_public_analysis_artifacts_exclude_private_paths_secrets_and_publication_fields():
    import csv

    root = Path(__file__).resolve().parents[2]
    analysis = root / EXPERIMENT / "analysis"
    csvs = list(analysis.glob("*.csv"))
    paths = csvs + [analysis / "report/run.receipt.json", analysis / "report/recoverability.html",
                    root / "src/revmeta/retrieval/analysis/recoverability.ipynb"]
    private = re.compile(
        r"(?i)(?<![a-z0-9])(?:[a-z]:[\\/]|/Users/|/home/)"
        r"|docs/development/|resources/history/|resources/evidence/|resources/profiles/"
        r"|(?:sk-|gh[pousr]_)[a-zA-Z0-9]{20,}"
    )
    for path in paths:
        assert not private.search(path.read_text(encoding="utf-8")), path
    forbidden = {"publication_text", "abstract", "quote", "evidence_quote", "chunk_text", "page_text"}
    for path in csvs:
        with path.open(encoding="utf-8", newline="") as stream:
            assert not forbidden.intersection(csv.DictReader(stream).fieldnames)


def test_descriptive_consistency(scientific_report_inputs):
    inputs, tables = scientific_report_inputs
    n = sum(c["evaluable"] for c in inputs.reference["concepts"])
    assert (
        tables["s04e-matched-fate-counts"].concepts.sum()
        == len(inputs.reference["concepts"]) - n
    )
    rejection = tables["s04d-rejection-reasons"]
    assert rejection.rejected_records.tolist() == [23, 45]
    assert rejection.rejected_with_only_rule_error.tolist() == [23, 45]
    pattern = tables["s05e-position-patterns"]
    assert (
        pattern[["same_position_first", "same_position_not_first", "position_changes"]]
        .sum(axis=1)
        .eq(n)
        .all()
    )
    assert (
        pattern.same_position_first.tolist()
        == tables["s06-criterion-counts"].Strict.tolist()
    )
    assert (
        pattern.same_position_first + pattern.same_position_not_first
    ).tolist() == tables["s05a-stable-counts"].stable_terms.tolist()
    expected = sum(
        1 / len(c["judged"]) for c in inputs.reference["concepts"] if c["evaluable"]
    )
    assert tables["s06-chance-definition"].expected_first.item() == pytest.approx(
        expected
    )


def test_p_values_and_display_labels(scientific_report_inputs):
    from revmeta.retrieval.analysis.report import p_value, header
    from revmeta.retrieval.analysis.report_tables import concept_name

    assert p_value(0.0004) == "< 0.001"
    assert p_value(0.033687) == "0.034"
    assert [
        concept_name(s)
        for s in ("x.ScopingReviewDesign", "x.SystematicMappingDesign", "x.WhitePaper")
    ] == ["Scoping review design", "Systematic mapping design", "White paper"]
    _, tables = scientific_report_inputs
    for frame in tables.values():
        for column in frame:
            assert not re.search(r"\bM[123]\b|revmeta:", header(column))


@pytest.mark.parametrize("state", ["unstaged", "staged", "untracked"])
def test_report_refuses_uncommitted_retrieval_source(tmp_path, state):
    from revmeta.retrieval.analysis.report import run_report

    subprocess.check_call(["git", "init", "-q", str(tmp_path)])
    source = tmp_path / "src/revmeta/retrieval/example.py"
    source.parent.mkdir(parents=True)
    source.write_text("value = 1\n", encoding="utf-8")
    commit(tmp_path)
    if state == "untracked":
        source = source.with_name("new.py")
    source.write_text("value = 2\n", encoding="utf-8")
    if state == "staged":
        subprocess.check_call(["git", "add", "."], cwd=tmp_path)
    with pytest.raises(ValueError, match="Report requires committed retrieval source"):
        run_report(tmp_path)
    assert not (tmp_path / EXPERIMENT).exists()


def test_figure5_keeps_expanded_intervals_and_labels_visible(scientific_report_inputs):
    import matplotlib.pyplot as plt
    from revmeta.retrieval.analysis.report import figure5
    from revmeta.retrieval.analysis.report_tables import report_facts

    inputs, tables = scientific_report_inputs
    summary = tables["s07-summary"].copy()
    summary.loc[summary.model.eq("M1"), "ci_lower"] = -0.9
    summary.loc[summary.model.eq("M3"), "cluster_ci_upper"] = 0.95
    figure = figure5(summary, report_facts(inputs, tables))
    try:
        lower, upper = figure.axes[0].get_xlim()
        assert lower < -0.9 and upper > 0.95
        figure.canvas.draw()
        renderer = figure.canvas.get_renderer()
        for text in figure.axes[0].texts:
            box = text.get_window_extent(renderer)
            assert box.x0 >= 0 and box.x1 <= figure.bbox.width
            assert box.y0 >= 0 and box.y1 <= figure.bbox.height
    finally:
        plt.close(figure)


def test_run_receipt_lists_every_analysis_payload(tmp_path):
    from types import SimpleNamespace
    from revmeta.retrieval.analysis.report import write_outputs, finish_run

    inputs = SimpleNamespace(
        source_commit="a" * 40, input_sha256={"frozen/input": "b" * 64}
    )
    frame = pd.DataFrame({"value": [0.25, 0.75]})
    context = write_outputs(
        tmp_path,
        inputs,
        {"example": frame},
        {"example": b"png"},
        {"count": "2"},
        "c" * 40,
    )
    out = tmp_path / EXPERIMENT / "analysis"
    (out / "report").mkdir()
    (out / "report/recoverability.html").write_text(
        "<html>report</html>", encoding="utf-8"
    )
    (out / "judged-ranks.receipt.json").write_text("{}", encoding="utf-8")
    (out.parent / "index.json").write_text(
        json.dumps(
            {"files": {"inputs/frozen.json": "pin", "analysis/removed.csv": "old"}}
        )
    )
    receipt = finish_run(tmp_path, context)
    paths = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()} - {
        "report/run.receipt.json"
    }
    assert set(receipt["outputs"]) == paths
    for name in paths:
        assert receipt["outputs"][name]["sha256"] == sha256((out / name).read_bytes())
    assert receipt["outputs"]["example.csv"]["rows"] == 2
    index = json.loads((out.parent / "index.json").read_bytes())["files"]
    assert "analysis/removed.csv" not in index
    assert index["inputs/frozen.json"] == "pin"
