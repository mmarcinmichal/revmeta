"""Synthetic file pins and analysis-only checks; no private history or model calls."""

import copy
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys

import pytest

pd = pytest.importorskip("pandas")
for dependency in ("scipy", "matplotlib", "nbformat", "nbclient", "jinja2"):
    pytest.importorskip(dependency)

from revmeta.retrieval.analysis import load_inputs, judged_ranks
from revmeta.retrieval.analysis.data import EXPERIMENT, PROFILES, ANALYSIS, TABLE_FILES, original_path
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
        name = f"{PROFILES}/series-{series}.json"
        exports[series] = {
            "path": original_path(name),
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
    pins.update({f"{PROFILES}/series-{s}.json": pin["sha256"] for s, pin in exports.items()})
    put(tmp_path, f"{ANALYSIS}/run.receipt.json", {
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
        f"{PROFILES}/series-A.json",
    ],
)
def test_loader_rejects_tree_hash_mismatch(snapshot, name):
    path = snapshot / name
    path.write_bytes(path.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_inputs(snapshot)


def test_loader_rejects_input_missing_from_run_receipt(snapshot):
    path = snapshot / ANALYSIS / "run.receipt.json"
    receipt = json.loads(path.read_bytes())
    del receipt["inputs"][f"{EXPERIMENT}/tables/recoverability-results.csv"]
    put(snapshot, f"{ANALYSIS}/run.receipt.json", receipt)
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
    pd.testing.assert_frame_equal(frame, judged_ranks(inputs))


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
    for lower in (-0.01, 0, 0.01, 0.02):
        modified = copy.deepcopy(inputs)
        modified.tables["s07-summary"].loc[
            lambda d: d.model.eq("M3"), "cluster_ci_lower"
        ] = lower
        with pytest.raises(AssertionError, match="G3.*0 < cluster_ci_lower < 0.01"):
            claim_guards(modified, modified.tables)
    assert all(path.startswith(f"{ANALYSIS}/data/") for path in inputs.input_sha256)


def test_report_facts_match_the_committed_run_receipt(scientific_report_inputs):
    from revmeta.retrieval.analysis.report_tables import report_facts

    inputs, tables = scientific_report_inputs
    root = Path(__file__).resolve().parents[2]
    committed = (root / ANALYSIS / "run.receipt.json").read_bytes()
    expected = json.loads(committed)["facts"]
    actual = report_facts(inputs, tables)
    assert len(actual) == 116
    assert actual == expected


def test_process_answers_use_computed_facts_and_reject_receipt_difference(scientific_report_inputs):
    from revmeta.retrieval.analysis.report_tables import MODEL_IDS

    inputs, tables = scientific_report_inputs
    source = (Path(__file__).resolve().parents[2] / ANALYSIS / "recoverability-analysis.qmd").read_text(encoding="utf-8")
    cell = re.search(r"```\{python\}\n#\| label: research-question-answers\n(.*?)\n```", source, re.S).group(1)
    rendered = []

    def run(recorded_inputs):
        namespace = {
            "term_results": tables["s07-summary"],
            "criterion_counts": tables["s06-criterion-counts"],
            "strict_all": tables["s06-strict-all-models"],
            "evaluable": range(tables["s06-term-recoverability"].term.nunique()),
            "MODEL_IDS": MODEL_IDS, "inputs": recorded_inputs, "F": {},
        }
        namespace["narrative"] = lambda text: rendered.append(text.format(**namespace["F"]))
        exec(compile(cell, "research-question-answers", "exec"), namespace)
        return namespace["F"]

    computed = run(inputs)
    assert len(computed) == 8
    assert computed == {name: inputs.facts[name] for name in computed}
    for name in computed:
        changed = copy.deepcopy(inputs)
        changed.facts[name] = "altered receipt fact"
        with pytest.raises(AssertionError, match="Research-question facts differ.*" + name):
            run(changed)
    assert len(rendered) == 1


def test_analysis_import_chain_contains_only_analysis_and_pure_retrieval_helpers():
    root = Path(__file__).resolve().parents[2]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root / "src")
    loaded = json.loads(subprocess.check_output(
        [sys.executable, "-c", "import json,sys; import revmeta.retrieval.analysis.report; import revmeta.retrieval.assessment; "
         "print(json.dumps({n:m.__file__ for n,m in sys.modules.items() if n.startswith('revmeta')}))"],
        cwd=root, env=env, text=True,
    ))
    assert set(loaded) == {
        "revmeta", "revmeta.retrieval", "revmeta.retrieval.io", "revmeta.retrieval.metrics", "revmeta.retrieval.assessment",
        "revmeta.retrieval.analysis", "revmeta.retrieval.analysis.data",
        "revmeta.retrieval.analysis.judged_ranks", "revmeta.retrieval.analysis.statistics",
        "revmeta.retrieval.analysis.report_tables", "revmeta.retrieval.analysis.report",
    }
    assert all(Path(path).resolve().is_relative_to(root / "src") for path in loaded.values())
    import ast
    forbidden = {"dense", "lexical", "text", "cli", "adapters", "path_b"}
    for name, path in loaded.items():
        if not name.startswith("revmeta.retrieval"):
            continue
        for node in ast.walk(ast.parse(Path(path).read_text(encoding="utf-8"))):
            names = ([node.module or ""] if isinstance(node, ast.ImportFrom)
                     else [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            assert not any(forbidden.intersection(n.split(".")) for n in names), (name, names)


def test_public_analysis_artifacts_exclude_private_paths_secrets_and_publication_fields():
    import csv

    root = Path(__file__).resolve().parents[2]
    analysis = root / ANALYSIS
    csvs = list((analysis / "tables").glob("*.csv"))
    paths = csvs + [analysis / "run.receipt.json", analysis / "recoverability.html",
                    analysis / "recoverability-analysis.html",
                    analysis / "recoverability.qmd",
                    analysis / "recoverability-analysis.qmd"]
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
@pytest.mark.parametrize("relative", ["src/revmeta/retrieval/example.py", f"{ANALYSIS}/recoverability.qmd", f"{ANALYSIS}/recoverability-analysis.qmd"])
def test_report_refuses_uncommitted_retrieval_source(tmp_path, state, relative):
    from revmeta.retrieval.analysis.report import run_report

    subprocess.check_call(["git", "init", "-q", str(tmp_path)])
    source = tmp_path / relative
    source.parent.mkdir(parents=True)
    (tmp_path / "README.md").write_text("synthetic committed root\n", encoding="utf-8")
    if state != "untracked":
        source.write_text("value = 1\n", encoding="utf-8")
    commit(tmp_path)
    source.write_text("value = 2\n", encoding="utf-8")
    if state == "staged":
        subprocess.check_call(["git", "add", "."], cwd=tmp_path)
    with pytest.raises(ValueError, match="Report requires committed retrieval source"):
        run_report(tmp_path)
    assert not (tmp_path / ANALYSIS / "run.receipt.json").exists()


@pytest.mark.parametrize("other", [None, "src/revmeta/retrieval/analysis/notes.txt"])
def test_report_source_check_ignores_untracked_bytecode_only(tmp_path, other):
    from revmeta.retrieval.analysis.report import run_report

    subprocess.check_call(["git", "init", "-q", str(tmp_path)])
    (tmp_path / "README.md").write_text("synthetic committed root\n", encoding="utf-8")
    commit(tmp_path)
    bytecode = ["src/revmeta/retrieval/__pycache__/io.cpython-312.pyc",
                "src/revmeta/retrieval/analysis/__pycache__/data.cpython-312.pyc",
                "src/revmeta/retrieval/analysis/stray.pyc"]
    for name in bytecode + ([other] if other else []):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_bytes(b"synthetic")
    if other:
        with pytest.raises(ValueError, match="Report requires committed retrieval source") as error:
            run_report(tmp_path)
        assert other in str(error.value) and ".pyc" not in str(error.value)
    else:
        # The source check passes; the synthetic tree then lacks the report sources.
        with pytest.raises(FileNotFoundError):
            run_report(tmp_path)
    assert not (tmp_path / ANALYSIS / "run.receipt.json").exists()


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


def test_run_receipt_lists_exactly_the_lean_outputs(tmp_path):
    from types import SimpleNamespace
    from revmeta.retrieval.analysis.report import write_outputs, finish_run

    inputs = SimpleNamespace(source_commit="a" * 40, input_sha256={"frozen/input": "b" * 64})
    frame = pd.DataFrame({"value": [0.25, 0.75]})
    context = write_outputs(tmp_path, inputs, {name: frame for name in TABLE_FILES}, {"count": "2"}, "c" * 40)
    out = tmp_path / ANALYSIS
    for name in ("recoverability.html", "recoverability-analysis.html"):
        (out / name).write_text("<html>report</html>", encoding="utf-8")
    receipt = finish_run(tmp_path, context)
    paths = {"recoverability.html", "recoverability-analysis.html", *["tables/" + name for name in TABLE_FILES.values()]}
    assert set(receipt["outputs"]) == paths
    for name in paths:
        assert receipt["outputs"][name]["sha256"] == sha256((out / name).read_bytes())
        assert receipt["outputs"][name]["rows"] == (2 if name.endswith(".csv") else None)
    assert {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()} == paths | {"run.receipt.json"}


def test_lean_analysis_folder_has_only_declared_files():
    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / ANALYSIS / "run.receipt.json").read_bytes())
    data = {name.removeprefix(ANALYSIS + "/") for name in receipt["inputs"]}
    assert len(data) == 12 and all(name.startswith("data/") for name in data)
    expected = {"README.md", "recoverability.qmd", "recoverability-analysis.qmd", "run.receipt.json",
                "recoverability.html", "recoverability-analysis.html", *["tables/" + name for name in TABLE_FILES.values()],
                *data}
    actual = {p.relative_to(root / ANALYSIS).as_posix() for p in (root / ANALYSIS).rglob("*") if p.is_file()}
    assert actual == expected
    assert not list((root / "src/revmeta/retrieval/analysis").glob("*.ipynb"))
    assert not (root / original_path(EXPERIMENT + "/analysis")).exists()


def test_registry_copy_requires_its_recorded_blob_without_private_history(tmp_path):
    import shutil
    from revmeta.retrieval.analysis.data import load_report_inputs
    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / ANALYSIS / "run.receipt.json").read_bytes())
    for name in receipt["inputs"]:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / name, target)
    freeze_path = f"{EXPERIMENT}/inputs/freeze.json"
    freeze = json.loads((tmp_path / freeze_path).read_bytes())
    freeze["accepted_scientific_lock"]["registry"]["revision"] = "0" * 40
    receipt["inputs"][freeze_path] = put(tmp_path, freeze_path, freeze)
    put(tmp_path, f"{ANALYSIS}/run.receipt.json", receipt)
    with pytest.raises(ValueError, match="recorded source Git blob"):
        load_report_inputs(tmp_path)


def test_data_copies_equal_their_private_originals():
    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / ANALYSIS / "run.receipt.json").read_bytes())
    # The vocabulary source is its recorded blob, not a mutable live registry.
    from revmeta.retrieval.analysis.data import VOCABULARY
    freeze = json.loads((root / EXPERIMENT / "inputs/freeze.json").read_bytes())
    name = f"{VOCABULARY}/registry.json"
    source = (root / name).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(source)).encode("ascii") + b"\0" + source).hexdigest()
    assert blob == freeze["accepted_scientific_lock"]["registry"]["revision"]
    assert sha256(source) == receipt["inputs"][name]
    present = {name: path for name in receipt["inputs"]
               if not name.startswith(f"{VOCABULARY}/") and (path := root / original_path(name)).is_file()}
    for name, path in present.items():
        assert sha256(path.read_bytes()) == sha256((root / name).read_bytes()) == receipt["inputs"][name], name


@pytest.mark.parametrize("column,changed", [("position", 3), ("count", 36), ("class", "non_positive"), ("ap", 0.6)])
def test_process_checkpoint_comparison_reports_a_changed_value(column, changed):
    from revmeta.retrieval.analysis.report import comparison

    expected = pd.DataFrame([{"key": "term", "position": 2, "count": 35, "class": "positive", "ap": 0.5}])
    actual = expected.copy()
    assert comparison(actual, expected, keys=["key"]).empty
    actual.loc[0, column] = changed
    differences = comparison(actual, expected, keys=["key"])
    assert differences.column.tolist() == [column]
    actual = expected.copy()
    actual.loc[0, "ap"] += 1e-14
    assert comparison(actual, expected, keys=["key"]).empty


@pytest.mark.parametrize("report", ["recoverability.qmd", "recoverability-analysis.qmd"])
def test_report_reproduces_from_a_clean_kernel_without_writes(tmp_path, report):
    import nbformat
    from nbclient import NotebookClient

    root = Path(__file__).resolve().parents[2]
    sources = root / "src/revmeta/retrieval"
    experiment = root / ANALYSIS
    before = {p: sha256(p.read_bytes()) for area in (sources, experiment)
              for p in area.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    from revmeta.retrieval.analysis.report import quarto_command
    path = root / ANALYSIS / report
    converted = tmp_path / "report.ipynb"
    subprocess.check_call([*quarto_command(), "convert", str(path), "--output", str(converted)], cwd=root)
    notebook = nbformat.read(converted, as_version=4)
    assert b"\r" not in path.read_bytes()
    assert all(not c.get("outputs") and c.get("execution_count") is None
               for c in notebook.cells if c.cell_type == "code")
    client = NotebookClient(notebook, timeout=180, record_timing=False, kernel_name="python3",
                            resources={"metadata": {"path": str(root)}})
    client.km = client.create_kernel_manager()
    client.km.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client.execute()
    assert not any(o.output_type == "error" for c in notebook.cells if c.cell_type == "code" for o in c.outputs)
    after = {p: sha256(p.read_bytes()) for area in (sources, experiment)
             for p in area.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    assert after == before
