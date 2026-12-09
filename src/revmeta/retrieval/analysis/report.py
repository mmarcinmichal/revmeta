"""Report display and one run receipt; scientific input I/O belongs to data.py."""

import io
import json
import re
import subprocess
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.colors import ListedColormap
from matplotlib.ticker import FormatStrFormatter
import numpy as np
import pandas as pd
import scipy

from ..io import sha256
from .data import ANALYSIS, TABLE_FILES, AnalysisInputs, load_report_inputs
from .report_tables import (METHODS, MODEL_IDS, MODEL_LABELS, WORDINGS, compute_tables, concept_name,
                            p_value, report_facts)
from .statistics import SEED

LABELS = {
    "facet": "Facet",
    "term": "Term (concept)",
    "model": "Model",
    "evaluable": "Evaluable",
    "document_id": "Document ID",
    "pilot_stratum": "Planned stratum",
    "reference_class": "Reference class",
    "positions": "Positive positions (q1,q2,q3)",
    "q1": "q1 position",
    "q2": "q2 position",
    "q3": "q3 position",
    "mean_ap": "Mean AP",
    "random_ap": "Random AP",
    "difference": "Mean AP minus random AP",
    "mean_difference": "Mean difference",
    "median_difference": "Median difference",
    "strict_3_of_3": "Strict (3/3)",
    "lenient_2_of_3": "Lenient (at least 2/3)",
    "definition_only_q1": "Definition query first (q1)",
    "judged_count": "Judged documents",
    "stable": "Same positive position in all queries",
    "stable_terms": "Stable terms",
    "terms": "Terms",
    "query_rows": "Query rows",
    "variant_type": "Query formulation",
    "rows_with_tied_boundary_groups": "Rows with mixed-class score ties",
    "rows_with_ap_tie_aware_not_equal_ap": "Rows with tie-aware AP different from AP",
    "inventory_terms": "Inventory terms",
    "evaluable_terms": "Evaluable terms",
    "not_evaluable_terms": "Not-evaluable terms",
    "reason": "Recorded reason",
    "statistic": "Statistic",
    "df": "Degrees of freedom",
    "p": "p",
    "holm_p": "Holm p",
    "ci_lower": "95% CI lower",
    "ci_upper": "95% CI upper",
    "n": "n",
    "nonzero_n": "Non-zero differences",
    "share_above_random": "Share of terms above random",
    "method_requested": "Requested method",
    "method_used": "Method used",
    "scipy_version": "SciPy version",
    "conclusion": "Conclusion",
    "coverage": "Agreed/planned pairs",
    "agreed_positives": "Agreed positives",
    "Definition_only": "Definition query first (q1)",
    "Lenient": "Lenient (at least 2/3)",
    "Strict": "Strict (3/3)",
    "document_n": "Positive documents",
    "document_nonzero_n": "Non-zero document differences",
    "document_statistic": "Document Wilcoxon statistic",
    "document_method_requested": "Document method requested",
    "document_method_used": "Document method used",
    "document_p": "Document p",
    "document_holm_p": "Document Holm p",
    "cluster_mean_difference": "Term mean difference (cluster check)",
    "cluster_ci_lower": "Cluster 95% CI lower",
    "cluster_ci_upper": "Cluster 95% CI upper",
    "level": "Coverage level",
    "facets": "Facets",
    "concepts": "Concepts",
    "concepts_not_covered": "Concepts outside SCALE-97",
    "source_paths": "Source paths",
    "fate": "Matched-publication fate",
    "series_A_state": "Series A state",
    "series_B_state": "Series B state",
}


def comparison(actual: pd.DataFrame, expected: pd.DataFrame, *, keys: list[str]) -> pd.DataFrame:
    """List every checkpoint difference; floats use the existing CSV tolerance."""
    import numpy as np

    left = actual.set_index(keys).sort_index()
    right = expected.set_index(keys).sort_index()
    if set(left.columns) != set(right.columns) or not left.index.equals(right.index):
        return pd.DataFrame([{"key": "structure", "column": "rows/columns",
                              "actual": repr((left.index.tolist(), left.columns.tolist())),
                              "expected": repr((right.index.tolist(), right.columns.tolist()))}])
    differences = []
    for column in right:
        a, b = left[column], right[column]
        if pd.api.types.is_numeric_dtype(a) and pd.api.types.is_numeric_dtype(b):
            floating = pd.api.types.is_float_dtype(a) or pd.api.types.is_float_dtype(b)
            same = (np.isclose(a.astype(float), b.astype(float), rtol=5e-12, atol=5e-13, equal_nan=True)
                    if floating else a.eq(b).to_numpy())
        else:
            same = (a.fillna("<NA>").eq(b.fillna("<NA>"))).to_numpy()
        for key in left.index[~same]:
            differences.append({"key": str(key), "column": column,
                                "actual": a.loc[key], "expected": b.loc[key]})
    return pd.DataFrame(differences, columns=["key", "column", "actual", "expected"])


def full_table(frame: pd.DataFrame, title: str) -> None:
    """Keep a complete intermediate table available without overwhelming the narrative."""
    from html import escape
    from IPython.display import HTML, display

    shown = frame.copy()
    for column in shown:
        if pd.api.types.is_string_dtype(shown[column]) or shown[column].dtype == object:
            shown[column] = shown[column].map(display_label)
    shown = shown.rename(columns={c: header(c) for c in shown})
    display(HTML("<details><summary>" + escape(display_label(title)) + "</summary>" +
                 shown.to_html(index=False, escape=True) + "</details>"))


def display_label(value: object) -> object:
    """Format display label."""
    if not isinstance(value, str):
        return value
    value = {"Embeddings": "Qwen3", "Embeddings (sensitivity)": "bge-m3"}.get(value, value)
    for old, new in zip(MODEL_IDS, METHODS):
        value = re.sub(f"\\b{old}\\b", new, value)
    if value.startswith("revmeta:"):
        return concept_name(value)
    return value


class DisplayTable:
    def __init__(self, html):
        self.html = html

    def _repr_html_(self):
        return self.html

    def __repr__(self):
        return "Report table"


def header(column: str) -> str:
    """Format header."""
    if column.endswith(" definition_only_q1"):
        return display_label(column.split(" ", 1)[0]) + " " + LABELS["definition_only_q1"]
    if column == "M1 mean_ap":
        return "BM25 mean AP"
    if column == "M2 mean_ap":
        return "Qwen3 mean AP"
    if column == "M3 mean_ap":
        return "bge-m3 mean AP"
    return display_label(LABELS.get(column, column))


def display_table(frame: pd.DataFrame, name: str, *, ci_decimals: int = 2) -> DisplayTable:
    """Format a table, with optional extra precision for confidence bounds."""
    shown = frame.copy()
    for column in shown:
        if pd.api.types.is_string_dtype(shown[column]) or shown[column].dtype == object:
            shown[column] = shown[column].map(display_label)
    shown = shown.rename(columns={c: header(c) for c in shown})
    formats = {}
    for column in frame:
        if column in ("95% CI", "95% CI (publications)"):
            formats[header(column)] = lambda v: (
                "[" + ", ".join((f"{x:+.2f}" for x in json.loads(v))) + "]"
            )
        if pd.api.types.is_float_dtype(frame[column]):
            low = column.lower()
            formats[header(column)] = (
                p_value
                if low == "p" or low.endswith("_p") or "holm p" in low
                else "{:." + str(ci_decimals) + "f}"
                if low.endswith(("ci_lower", "ci_upper"))
                else "{:+.2f}"
                if "difference" in low
                else "{:.2f}"
            )
    return DisplayTable(
        shown.style.format(formats, na_rep="NA")
        .set_uuid(name)
        .hide(axis="index")
        .to_html()
    )


def figure_png(figure: plt.Figure, *, legacy: bool = False) -> bytes:
    """Render a figure once for both the HTML display and its PNG payload."""
    buffer = io.BytesIO()
    figure.savefig(
        buffer,
        dpi=150 if legacy else 200,
        bbox_inches="tight" if legacy else None,
        metadata={"Software": "RevMeta RET-016" if legacy else "RevMeta RET-019"},
        facecolor="white",
    )
    plt.close(figure)
    return buffer.getvalue()


def figure_image(png: bytes, *, alt: str) -> object:
    """Display unchanged PNG bytes with alt text in notebook and HTML exports."""
    from base64 import b64encode
    from html import escape
    from IPython.display import HTML

    data = b64encode(png).decode("ascii")
    return HTML('<img src="data:image/png;base64,' + data + '" alt="' + escape(alt) + '">')


def write_outputs(
    root: Path,
    inputs: AnalysisInputs,
    tables: dict,
    facts: dict,
    code_commit: str,
) -> dict:
    """Write only the six retained tables; figures stay in the rendered reports."""
    out = Path(root) / ANALYSIS
    (out / "tables").mkdir(parents=True, exist_ok=True)
    rows = {}
    for key, filename in TABLE_FILES.items():
        frame = tables[key]
        name = "tables/" + filename
        (out / name).write_bytes(frame.to_csv(
            index=False, lineterminator="\n", float_format="%.17g"
        ).encode("utf-8"))
        rows[name] = len(frame)
    return {
        "record": "RET-019",
        "code_commit": code_commit,
        "source_commit": inputs.source_commit,
        "inputs": dict(sorted(inputs.input_sha256.items())),
        "facts": facts,
        "rows": rows,
        "parameters": {
            "seed": 20261204,
            "bootstrap_resamples": 10000,
            "wording_resampling": "one shared term-index matrix",
            "cluster_unit": "agreed-positive publication",
            "adjustment": "Holm within question",
            "figure_dpi": {"legacy": 150, "report": 200},
            "csv_float_format": "%.17g",
        },
        "versions": {
            "numpy": np.__version__, "pandas": pd.__version__,
            "scipy": scipy.__version__, "matplotlib": matplotlib.__version__,
        },
    }


def finish_run(root: Path, context: dict) -> dict:
    """Pin exactly two HTML reports and six CSVs in the single run receipt."""
    out = Path(root) / ANALYSIS
    row_counts = context.pop("rows")
    names = ["recoverability.html", "recoverability-analysis.html", *row_counts]
    context["outputs"] = {
        name: {"sha256": sha256((out / name).read_bytes()), "rows": row_counts.get(name)}
        for name in sorted(names)
    }
    (out / "run.receipt.json").write_text(
        json.dumps(context, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8", newline="\n",
    )
    return context


def quarto_command() -> list[str]:
    """Use the CLI entry point installed in this interpreter's pinned extra."""
    import os
    import sysconfig

    return [str(Path(sysconfig.get_path("scripts")) / ("quarto.exe" if os.name == "nt" else "quarto"))]


REPORTS = ("recoverability.qmd", "recoverability-analysis.qmd")


def run_report(root: Path) -> dict:
    """Render both Quarto reports in temporary storage, then write the tables and one receipt."""
    import os
    import sys
    import tempfile
    import shutil
    import importlib.metadata
    import platform
    import nbformat
    import nbclient

    root = Path(root).resolve()
    source_paths = ["src/revmeta/retrieval", *(f"{ANALYSIS}/{name}" for name in REPORTS)]
    status = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", *source_paths],
        cwd=root, text=True,
    )
    # Python bytecode is not source; the public base has no .gitignore to hide it.
    dirty = "".join(
        line + "\n" for line in status.splitlines()
        if not (line.startswith("?? ") and ("/__pycache__/" in "/" + line[3:] or line.endswith(".pyc")))
    )
    if dirty:
        raise ValueError("Report requires committed retrieval source; uncommitted changes:\n" + dirty)
    out = root / ANALYSIS
    env = os.environ.copy()
    env["QUARTO_PYTHON"] = sys.executable
    env["PYTHONPATH"] = str(root / "src")
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
    rendered = {}
    # Quarto may create intermediate notebooks and resource folders. They never enter the bundle.
    with tempfile.TemporaryDirectory(prefix="revmeta-quarto-") as temporary:
        for name in REPORTS:
            qmd = Path(temporary) / name
            shutil.copyfile(out / name, qmd)
            subprocess.run([*quarto_command(), "render", str(qmd), "--to", "html",
                            "--execute-dir", str(root), "--no-execute-daemon"],
                           cwd=root, env=env, check=True)
            rendered[qmd.with_suffix(".html").name] = qmd.with_suffix(".html").read_bytes()
    inputs = load_report_inputs(root)
    tables = compute_tables(inputs)
    code_commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    context = write_outputs(root, inputs, tables, report_facts(inputs, tables), code_commit)
    for name, html in rendered.items():
        (out / name).write_bytes(html)
    context["versions"].update({
        "nbformat": nbformat.__version__, "nbclient": nbclient.__version__,
        "python": platform.python_version(),
        "quarto-cli": importlib.metadata.version("quarto-cli"),
        "quarto": subprocess.check_output([*quarto_command(), "--version"], text=True).strip(),
    })
    return finish_run(root, context)


FIGURE_TITLES = ['From the vocabulary to the scored rankings', 'Worked example: where each method placed the agreed positive of *Scoping review design*', 'Why {not_evaluable} concepts could not be evaluated: what happened to the planned matched publication', 'Experiment 1: mean AP of each method compared with a random order', 'Advantage over a random ranking, with 95% intervals', 'Experiment 2: mean AP by query wording', 'Does the position of the agreed positive change with the wording?', 'Experiment 3: how many concepts are recovered?', 'Concept by concept: how many of the three queries ranked the agreed positive first']
COLORS = ('#0072B2', '#E69F00', '#009E73')
SLUGS = ('f1-design', 'f2-worked-example', 'f3-matched-fate', 'f4-mean-ap-vs-random', 'f5-advantage-forest', 'f6-wording-means', 'f7-same-position', 'f8-recovered-counts', 'f9-concept-heatmap')

def canvas(n: int, facts: dict[str, str], *, height: float=5, subplots: int | None=None) -> tuple[plt.Figure, plt.Axes | np.ndarray]:
    """Create the report canvas with its approved title."""
    plt.rcParams.update({'font.size': 10, 'axes.titlesize': 12, 'axes.labelsize': 10, 'svg.hashsalt': 'RET-019'})
    if subplots:
        fig, axes = plt.subplots(1, subplots, figsize=(8, height))
    else:
        fig, axes = plt.subplots(figsize=(8, height))
    title = FIGURE_TITLES[n - 1].format(**facts).replace('*', '')
    fig.suptitle(textwrap.fill(title, 82), fontsize=12, y=0.985)
    return (fig, axes)

def summary_rows(frame: pd.DataFrame) -> pd.DataFrame:
    """Order the summary by the fixed model identifiers."""
    return frame.set_index('model').loc[list(MODEL_IDS)]

def figure1(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 1 from its in-memory table."""
    fig, ax = canvas(1, F, height=4.9)
    ax.axis('off')
    ax.set(xlim=(0, 1), ylim=(0, 1))
    positions = {'B1': (0.015, 0.64, 0.225, 0.30), 'B2': (0.265, 0.64, 0.225, 0.30), 'B3': (0.515, 0.64, 0.225, 0.30), 'B4': (0.765, 0.64, 0.225, 0.30), 'B5b': (0.54, 0.42, 0.20, 0.16), 'B5a': (0.805, 0.07, 0.185, 0.30), 'B6': (0.605, 0.07, 0.18, 0.30), 'B7': (0.405, 0.07, 0.18, 0.30), 'B8': (0.205, 0.07, 0.18, 0.30), 'B9': (0.005, 0.07, 0.18, 0.30)}
    for r in data.itertuples():
        x, y, w, h = positions[r.box_id]
        grey = r.box_id == 'B5b'
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.005', facecolor='#EEEEEE' if grey else 'white', edgecolor='#999999' if grey else '#444444'))
        label = r.label_template.format(**json.loads(r.values_used))
        label = '\n'.join((textwrap.fill(line, 25 if w > 0.2 else 20) for line in label.splitlines()))
        ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=8, color='#777777' if grey else '#222222')
    for a, b in [('B1', 'B2'), ('B2', 'B3'), ('B3', 'B4'), ('B4', 'B5b'), ('B4', 'B5a'), ('B5a', 'B6'), ('B6', 'B7'), ('B7', 'B8'), ('B8', 'B9')]:
        if (a, b) == ('B4', 'B5b'):
            ax.annotate('', xy=(0.74, 0.50), xytext=(0.80, 0.64), arrowprops={'arrowstyle': '->', 'color': '#777777', 'lw': 1.2})
            continue
        x, y, w, h = positions[a]
        xx, yy, ww, hh = positions[b]
        start = (x + w, y + h / 2) if yy == y and xx > x else (x, y + h / 2) if yy == y else (x + w / 2, y)
        end = (xx, yy + hh / 2) if yy == y and xx > x else (xx + ww, yy + hh / 2) if yy == y else (xx + ww / 2, yy + hh)
        ax.annotate('', xy=end, xytext=start, arrowprops={'arrowstyle': '->', 'color': '#777777', 'lw': 1.2})
    fig.subplots_adjust(left=0.01, right=0.99, top=0.88, bottom=0.02)
    return fig

def figure2(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 2 from its in-memory table."""
    fig, axes = canvas(2, F, height=5.6, subplots=3)
    for method, color, ax in zip(METHODS, COLORS, axes):
        rows = data[data.method.eq(method)]
        mean = rows.groupby('wording').ap.first().mean()
        ax.set_title(f'{method} · mean AP {mean:.2f}', fontsize=10)
        ax.set(xlim=(-0.55, 2.55), ylim=(3.85, 0.3))
        ax.set_xticks(range(3), ['Definition', 'Paraphrase', 'Plain\nlanguage'], fontsize=8)
        ax.set_yticks([1, 2, 3], ['1', '2', '3'])
        ax.tick_params(length=0)
        if method == METHODS[0]:
            ax.set_ylabel('Position')
        for x, wording in enumerate(WORDINGS):
            group = rows[rows.wording.eq(wording)]
            for r in group.itertuples():
                positive = r.reference_class == 'positive'
                ax.add_patch(FancyBboxPatch((x - 0.42, r.judged_rank - 0.33), 0.84, 0.66, boxstyle='round,pad=0.02', facecolor=color if positive else 'white', edgecolor=color if positive else '#AAAAAA'))
                ax.text(x, r.judged_rank - 0.04 if not positive else r.judged_rank, f'D{r.document_id}', ha='center', va='center', color='white' if positive else '#666666', weight='bold' if positive else 'normal', fontsize=9)
                if not positive:
                    ax.text(x, r.judged_rank + 0.19, r.pilot_stratum, ha='center', fontsize=7, color='#777777')
            ax.text(x, 3.65, f'AP {group.ap.iloc[0]:.2f}', ha='center', fontsize=9)
        for spine in ax.spines.values():
            spine.set_visible(False)
    fig.text(0.5, 0.025, f"Random order: AP {F['ex_rand']} (three judged publications)", ha='center', fontsize=10)
    fig.subplots_adjust(top=0.78, bottom=0.18, left=0.07, right=0.99, wspace=0.24)
    return fig

def figure3(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 3 from its in-memory table."""
    rows = data.sort_values('concepts', ascending=False, kind='stable')
    fig, ax = canvas(3, F, height=6.4)
    y = np.arange(len(rows))
    ax.barh(y, rows.concepts, color=['#444444'] + ['#BBBBBB'] * (len(rows) - 1))
    ax.set_yticks(y, [textwrap.fill(v, 36) for v in rows.label], fontsize=9)
    ax.invert_yaxis()
    for yy, r in zip(y, rows.itertuples()):
        ax.text(r.concepts + 0.5, yy, f'{r.concepts} · {r.share:.0%}', va='center', fontsize=9)
    ax.set_xlabel(f"Non-evaluable concepts (n = {F['not_evaluable']})")
    ax.set_xlim(0, rows.concepts.max() * 1.27)
    ax.text(rows.concepts.max() / 2, 0, textwrap.fill('All rejections: “' + F['rule_error'] + '”', 32), fontsize=8, color='white', ha='center', va='center')
    fig.subplots_adjust(left=0.42, right=0.97, top=0.8, bottom=0.25)
    return fig

def figure4(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 4 from its in-memory table."""
    r = summary_rows(data)
    fig, ax = canvas(4, F, height=4.5)
    for i, (model, color) in enumerate(zip(MODEL_IDS, COLORS)):
        row = r.loc[model]
        ax.plot([row.random_ap, row.mean_ap], [i, i], color=color, lw=2)
        ax.scatter(row.random_ap, i, color='#7F7F7F', s=55, zorder=3)
        ax.scatter(row.mean_ap, i, color=color, s=65, zorder=3)
        ax.text((row.random_ap + row.mean_ap) / 2, i - 0.15, f'{row.mean_difference:+.2f}', ha='center', fontsize=10)
    ax.plot([], [], marker='o', color='#7F7F7F', linestyle='--', label='Random order')
    ax.legend(loc='lower left')
    ax.set_yticks(range(3), METHODS)
    ax.set(xlim=(0, 1), ylim=(2.6, -0.6), xlabel='Mean AP')
    ax.xaxis.set_major_formatter(FormatStrFormatter('%.2f'))
    fig.subplots_adjust(left=0.14, right=0.97, top=0.78, bottom=0.16)
    return fig

def figure5(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 5 from its in-memory table."""
    r = summary_rows(data)
    fig, ax = canvas(5, F, height=5.4)
    labels = []
    for i, (model, method, color) in enumerate(zip(MODEL_IDS, METHODS, COLORS)):
        row = r.loc[model]
        for j, (lo, hi, p, n, level) in enumerate([(row.ci_lower, row.ci_upper, row.holm_p, F['evaluable'], 'concept'), (row.cluster_ci_lower, row.cluster_ci_upper, row.document_holm_p, F['pos_docs'], 'publication')]):
            y = i * 3 + j
            ax.plot([lo, hi], [y, y], color=color, lw=2)
            ax.scatter(row.mean_difference, y, color=color if j == 0 else 'white', edgecolor=color, s=55, zorder=3)
            ax.text(1.05, y, p_value(p), transform=ax.get_yaxis_transform(), ha='left', va='center', clip_on=False)
            labels.append(f'{method}: per {level} (n = {n})')
    ys = [i * 3 + j for i in range(3) for j in (0, 1)]
    ax.set_yticks(ys, labels, fontsize=9)
    ax.set_ylim(8, -1)
    ax.axvline(0, color='#444444', lw=1)
    ax.text(0, -0.7, 'no advantage', fontsize=8, ha='center')
    ax.text(1.05, 1.02, 'Holm p', transform=ax.transAxes, ha='left')
    ax.set_xlabel('Mean AP minus random-order AP')
    bounds = r[['ci_lower', 'ci_upper', 'cluster_ci_lower', 'cluster_ci_upper', 'mean_difference']].to_numpy()
    lower, upper = min(0.0, bounds.min()), max(0.0, bounds.max())
    padding = 0.08 * max(upper - lower, 0.05)
    ax.set_xlim(lower - padding, upper + padding)
    ax.xaxis.set_major_formatter(FormatStrFormatter('%+.2f'))
    fig.subplots_adjust(left=0.38, right=0.84, top=0.8, bottom=0.15)
    return fig

def figure6(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 6 from its in-memory table."""
    fig, ax = canvas(6, F, height=5.3)
    for method, key, color, offset in zip(METHODS, ('bm25', 'qwen', 'bge'), COLORS, (-0.08, 0, 0.08)):
        r = data[data.method.eq(method)].set_index('wording').loc[list(WORDINGS)]
        x = np.arange(3) + offset
        ax.errorbar(x, r.mean_ap, yerr=[r.mean_ap - r.ci_lower, r.ci_upper - r.mean_ap], color=color, marker='o', capsize=4, lw=1.5, label=f"{method} (Friedman Holm p = {F['f_' + key]})")
    ax.axhline(data.random_ap.iloc[0], color='#7F7F7F', ls='--', label='Random order')
    ax.set_xticks(range(3), WORDINGS)
    ax.set(ylim=(0.4, 1), ylabel='Mean AP')
    ax.grid(axis='y', alpha=0.15)
    ax.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
    ax.legend(loc='upper left', fontsize=9)
    fig.subplots_adjust(left=0.12, right=0.98, top=0.84, bottom=0.14)
    return fig

def figure7(data: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 7 from its in-memory table."""
    fig, ax = canvas(7, F, height=5.4)
    for i, (method, color) in enumerate(zip(METHODS, COLORS)):
        r = data[data.method.eq(method)].iloc[0]
        left = 0
        for j, col in enumerate(('same_position_first', 'same_position_not_first', 'position_changes')):
            n = int(r[col])
            ax.barh(i, n, left=left, color=color if j < 2 else '#DDDDDD', alpha=0.4 if j == 1 else 1)
            if n:
                ax.text(left + n / 2, i, str(n), ha='center', va='center', color='white' if j == 0 else '#222222')
            left += n
    handles = [Patch(color='#777777', label='Same position for all wordings, first'), Patch(color='#777777', alpha=0.4, label='Same position for all wordings, not first'), Patch(color='#DDDDDD', label='Position changes between wordings')]
    ax.legend(handles=handles, loc='lower left', bbox_to_anchor=(0, 1.04), fontsize=9)
    ax.set_yticks(range(3), METHODS)
    ax.set_xlim(0, int(F['evaluable']))
    ax.invert_yaxis()
    ax.set_xlabel(f"Concepts (n = {F['evaluable']})")
    fig.subplots_adjust(left=0.14, right=0.97, top=0.66, bottom=0.14)
    return fig

def figure8(data: pd.DataFrame, chance: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 8 from its in-memory table."""
    fig, ax = canvas(8, F, height=5.8)
    x = np.arange(3)
    width = 0.23
    for i, (model, method, color) in enumerate(zip(MODEL_IDS, METHODS, COLORS)):
        r = data[data.model.eq(model)].iloc[0]
        values = [r.Strict, r.Lenient, r.Definition_only]
        bars = ax.bar(x + (i - 1) * width, values, width, color=color, label=method)
        ax.bar_label(bars, padding=3)
    expected = chance.expected_first.item()
    ax.plot([1.62, 2.38], [expected, expected], color='#7F7F7F', ls='--', lw=2)
    ax.text(2.4, expected, f'Random order: {expected:.1f}', fontsize=8, ha='left', va='center')
    ax.set_xticks(x, ['Strict\n(first for 3 of 3)', 'Lenient\n(first for ≥ 2 of 3)', 'Definition query first\n(first for the definition)'], fontsize=9)
    ax.set(ylim=(0, int(F['evaluable'])), xlim=(-0.6, 3), ylabel=f"Concepts (of {F['evaluable']})")
    ax.legend()
    ax.grid(axis='y', alpha=0.15)
    fig.text(0.5, 0.025, 'No random-order value for Strict and Lenient: the three queries of a concept are not independent.', ha='center', fontsize=8)
    fig.subplots_adjust(left=0.1, right=0.98, top=0.84, bottom=0.22)
    return fig

def figure9(data: pd.DataFrame, facets: pd.DataFrame, F: dict[str, str]) -> plt.Figure:
    """Draw report figure 9 from its in-memory table."""
    fig, ax = canvas(9, F, height=12)
    cmap = ListedColormap(['#F7F7F7', '#C6DBEF', '#6BAED6', '#08519C'])
    y = 0
    ys = []
    names = []
    for facet in facets.loc[facets.facet.ne('Overall'), 'facet']:
        group = data[data.facet.eq(facet)]
        order = group.groupby(['term', 'display_name']).first_count.sum().reset_index().sort_values(['first_count', 'display_name'], ascending=[False, True])
        ax.text(-0.66, y, facet, weight='bold', ha='left', va='center', fontsize=9, clip_on=False)
        ax.axhline(y + 0.45, color='#BBBBBB', lw=0.5)
        y += 0.85
        for row in order.itertuples():
            ys.append(y)
            names.append(row.display_name)
            for x, method in enumerate(METHODS):
                r = group[group.term.eq(row.term) & group.method.eq(method)].iloc[0]
                ax.add_patch(plt.Rectangle((x - 0.48, y - 0.35), 0.96, 0.7, color=cmap(int(r.first_count))))
                triple = '·'.join(r.positions.strip('()').replace(' ', '').split(','))
                ax.text(x, y, triple, ha='center', va='center', fontsize=8, color='white' if r.first_count >= 2 else '#222222')
            y += 0.8
        y += 0.25
    ax.set_yticks(ys, names, fontsize=8)
    ax.tick_params(axis='y', length=0)
    ax.set_xticks(range(3), METHODS)
    ax.xaxis.tick_top()
    ax.set(xlim=(-0.5, 2.5), ylim=(y, -0.7))
    for spine in ax.spines.values():
        spine.set_visible(False)
    handles = [Patch(facecolor=cmap(i), edgecolor='#AAAAAA', label=str(i)) for i in range(4)]
    fig.legend(handles=handles, title='Queries with the agreed positive first', ncol=4, loc='lower center', bbox_to_anchor=(0.56, 0.035), fontsize=9)
    fig.text(0.5, 0.018, 'Cell text: position of the agreed positive for the definition · paraphrase · plain-language query.', ha='center', fontsize=8)
    fig.subplots_adjust(left=0.47, right=0.97, top=0.9, bottom=0.105)
    return fig

def plot_terms(terms: pd.DataFrame, *, differences: bool=False) -> plt.Figure:
    """Draw the legacy per-term score distributions."""
    metric = 'difference' if differences else 'mean_ap'
    groups = [terms.loc[terms['model'].eq(model), metric].to_numpy() for model in MODEL_LABELS]
    figure, axis = plt.subplots(figsize=(8, 5))
    boxes = axis.boxplot(groups, tick_labels=['M1\nBM25', 'M2\nQwen3', 'M3\nbge-m3'], patch_artist=True, showfliers=False)
    colors = ['#3979AD', '#D5822B', '#4E9650']
    rng = np.random.default_rng(SEED)
    for index, (values, color, box) in enumerate(zip(groups, colors, boxes['boxes']), 1):
        box.set_facecolor(color)
        box.set_alpha(0.25)
        axis.scatter(index + rng.uniform(-0.075, 0.075, len(values)), values, s=24, color=color, alpha=0.8, zorder=3)
    if differences:
        axis.axhline(0, color='#444444', linewidth=1.2)
        axis.set_ylabel('Mean AP minus random AP per term')
    else:
        baseline = terms.loc[terms['model'].eq('M1'), 'random_ap'].mean()
        axis.axhline(baseline, color='#444444', linestyle='--', linewidth=1.2, label='Mean random AP')
        axis.set_ylabel('Mean AP per term')
        axis.legend(loc='lower right')
    axis.set_xlabel('Retrieval model')
    axis.yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
    axis.grid(axis='y', alpha=0.2)
    figure.tight_layout()
    return figure


if __name__ == "__main__":
    import argparse

    argparse.ArgumentParser(
        description="Render both recoverability reports and write the tables and run receipt."
    ).parse_args()
    root = next(
        p for p in (Path.cwd(), *Path.cwd().parents) if (p / "pyproject.toml").is_file()
    )
    run_report(root)
