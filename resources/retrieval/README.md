# RevMeta recoverability analysis — SCALE-97

[Read the offline HTML report](experiments/RET-001-collection/analysis/report/recoverability.html). The committed CSVs, saved rankings, figures and run receipt accompany the report under `experiments/RET-001-collection/`.

The frozen vocabulary version is **0008_revmeta_2; SCALE-97 pinned Rev3 candidate Codebook**. The pinned registry identifies itself as `revmeta-source-v2`; the Codebook Git blob is `ea49afd319532417fbc0ed70b4da10afa5a87a78`. The input hashes and original execution identity are recorded in [the run receipt](experiments/RET-001-collection/analysis/report/run.receipt.json).

Provenance paths in the inputs refer to source files not included in this release.

## Reproduce from committed data

Use Python 3.12 or later and the optional analysis dependencies:

```bash
python -m pip install -e ".[retrieval-analysis]" pytest
PYTHONPATH=src python -m pytest -q tests/retrieval/test_analysis.py
python -m ipykernel install --sys-prefix --name revmeta-retrieval-analysis --display-name "Python (RevMeta retrieval analysis)"
PYTHONPATH=src python -m revmeta.retrieval.analysis.report
```

On PowerShell, set `$env:PYTHONPATH='src'` before the Python commands. For interactive use, open `src/revmeta/retrieval/analysis/recoverability.ipynb` with the registered kernel. Clear notebook outputs before committing it.

The report command rebuilds the analysis from the committed CSVs, reference and rankings, with the recorded input SHA-256 checks. It does not rerun searches, load models or require publication text. It requires committed retrieval source and records the executing checkout's commit in the regenerated HTML and receipt. Keep the committed outputs for the original execution's provenance.

Codebook definitions retain the RevMeta vocabulary's Apache-2.0 licence; see the repository `LICENSE` and `CITATION.cff`. No publication text is included. This analysis does not create a tag, GitHub Release or DOI.
