# RevMeta recoverability analysis — SCALE-97

[Read the offline HTML report](analysis/recoverability/recoverability.html). The two self-contained reports, six result CSVs and run receipt live together in [the readable analysis folder](analysis/recoverability/README.md); the frozen inputs and rankings are byte-identical copies in its `data/` folder.

[Follow the reproducible analysis](analysis/recoverability/recoverability-analysis.html) for the step-by-step derivation, with analytical code and intermediate results visible. Its source is `resources/retrieval/analysis/recoverability/recoverability-analysis.qmd`; the summary report's source is `recoverability.qmd` in the same folder. Both use the same canonical calculations and the twelve pinned input files in `analysis/recoverability/data/`.

The frozen vocabulary version is **0008_revmeta_2; SCALE-97 pinned Rev3 candidate Codebook**. The pinned registry identifies itself as `revmeta-source-v2`; the Codebook Git blob is `ea49afd319532417fbc0ed70b4da10afa5a87a78`. The input hashes and original execution identity are recorded in [the run receipt](analysis/recoverability/run.receipt.json).

Provenance paths in the inputs refer to source files not included in this release.

## Reproduce from committed data

Use Python 3.12 or later and the optional analysis dependencies:

```bash
python -m pip install -e ".[retrieval-analysis]" pytest
python -m pytest -q tests/retrieval/test_analysis.py
python -m revmeta.retrieval.analysis.report
```

For interactive use, run the Python cells of either `.qmd` file in that folder; interactive execution writes no files.

The report command uses the pinned quarto-cli package and rebuilds the analysis from the committed CSVs, reference and rankings, with the recorded input SHA-256 checks. It does not rerun searches, load models or require publication text. It requires committed retrieval source and records the executing checkout's commit in the regenerated HTML and receipt. Keep the committed outputs for the original execution's provenance.

Codebook definitions retain the RevMeta vocabulary's Apache-2.0 licence; see the repository `LICENSE` and `CITATION.cff`. No publication text is included. This analysis does not create a tag, GitHub Release or DOI.
