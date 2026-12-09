# SCALE-97 recoverability analysis

Start with [the scientific summary](recoverability.html). Then read [the reproducible process view](recoverability-analysis.html) to follow the saved observations through reference selection, judged rankings, scoring and exploratory inference. Both HTML files are self-contained; their figures are embedded. The source documents are `recoverability.qmd` and `recoverability-analysis.qmd`. Python implementation lives in `src/revmeta/retrieval/analysis/` and the pure retrieval helpers it imports.

The study's frozen vocabulary version is **0008_revmeta_2; SCALE-97 pinned Rev3 candidate Codebook**. The registry identifies itself as `revmeta-source-v2`; the Codebook blob is `ea49afd319532417fbc0ed70b4da10afa5a87a78`. Definitions retain the vocabulary's Apache-2.0 licence; see the repository `LICENSE` and `CITATION.cff`. No publication text is included. Provenance paths inside inputs refer to source files not included in the release.

## Reproduce

Use Python 3.12 or later, from the repository root:

```bash
python -m pip install -e ".[retrieval-analysis]"
python -m revmeta.retrieval.analysis.report
```

The extra pins `quarto-cli==1.10.19` and the existing Python analysis packages. The command renders the Quarto summary and process view from clean kernels; it records the actual code commit and Quarto version. Commit source edits first: the command refuses uncommitted Python or `.qmd` source.

For interactive use, select that environment in PyCharm's Quarto plugin and execute the Python cells of `recoverability.qmd` or `recoverability-analysis.qmd`, or use Run All. Interactive cells compute and display in memory; they write no report artifacts. Only the report command writes the two HTMLs, six CSVs and `run.receipt.json`. Quarto intermediate files remain in temporary storage; no resource directory belongs beside the reports.

## Inputs in `data/`

The reports and the report command read only these twelve files. Each is a byte-identical copy of a frozen record; `run.receipt.json` pins them by SHA-256. Paths are relative to this folder: `data/experiment/` copies the RET-001 collection record, `data/profiles/` the two RET-013 profiling series and `data/vocabulary/` the vocabulary registry.

| Path | Origin and role | Key fields or columns |
| --- | --- | --- |
| `data/experiment/inputs/freeze.json` | Accepted experimental specification and scientific lock | concepts, concept_scopes, selected_documents, profile_exports, reference_rule, query_variants_sha256 |
| `data/experiment/inputs/query-variants.json` | Pinned blind definition/paraphrase/plain-language delivery | term, variant_id, type, text, author |
| `data/profiles/series-A.json` | Saved first profiling series; source observations | term, document_id, pilot_stratum, mechanically_valid, all_gates_met, gates, errors |
| `data/profiles/series-B.json` | Saved second profiling series; source observations | term, document_id, pilot_stratum, mechanically_valid, all_gates_met, gates, errors |
| `data/experiment/reference/reference.json` | Frozen cross-series reference; reproduction checkpoint | positive, non_positive, judged, excluded, series_states, evaluable, counts |
| `data/experiment/runs/bm25.json` | Saved lexical ranking; no search is rerun | term, variant_id, document_id, score, ranking |
| `data/experiment/runs/dense-primary.json` | Saved primary Qwen3 ranking | term, variant_id, model_role, document_id, score, ranking |
| `data/experiment/runs/dense-sensitivity.json` | Saved bge-m3 sensitivity ranking | term, variant_id, model_role, document_id, score, ranking |
| `data/experiment/results/recoverability.json` | Frozen scores, condensed orders and settings; checkpoint | methods, variants, condensed_document_ids, metrics, settings, counts |
| `data/experiment/tables/recoverability-concepts.csv` | Frozen query-level metrics despite the filename | term, facet, variant_id, method, evaluable, counts, ap, random_ap, na_reason |
| `data/experiment/tables/recoverability-results.csv` | Frozen facet/Overall results | facet, method, evaluable_concepts, inventory_concepts, coverage counts, ap, random_ap |
| `data/vocabulary/registry.json` | Frozen vocabulary registry | term, property, label, definition, depth |

Paths recorded inside `freeze.json` (profile exports, scientific lock) name the original records; the loader matches each to its `data/` copy by SHA-256 and never reads those paths. The historical `source_commit` and scientific-lock paths are provenance, not requests to load private Git history, PDFs or source documents. Reproduction requires no search engines, models, profiles adapter or private evidence.

## Six retained tables

| File | Content |
| --- | --- |
| [concept-results.csv](tables/concept-results.csv) | One concept × method row: positive positions, mean/random AP, exact-fraction difference and recovery criteria |
| [method-tests.csv](tables/method-tests.csv) | Per-method tests against random, effect summaries, concept bootstrap and publication-level dependence check |
| [wording-tests.csv](tables/wording-tests.csv) | Friedman test of the paired query wordings, with Holm correction across methods |
| [wording-means.csv](tables/wording-means.csv) | Mean AP and bootstrap interval per method × wording |
| [non-evaluable-concepts.csv](tables/non-evaluable-concepts.csv) | Matched-publication fate and both stored series states for each non-evaluable concept |
| [facets.csv](tables/facets.csv) | Descriptive facet/Overall coverage and mean AP |

Every other table and all figures remain computed in memory and displayed in the reports. The process narrative explains the original input data, intermediate observations and statistical samples; its independent comparison labels remain unchanged. `data.load_checkpoints` maps those labels to the six committed tables or the frozen records in `data/`: position/stability/criterion checks use `concept-results.csv`; wording means use `wording-means.csv`; dependence results use columns of `method-tests.csv`; judged positions use the frozen `recoverability.json` condensed orders with reference classes and saved strata. Expected values never come from the process's reproduced frames.

The statistical plan remains exploratory, with unchanged methods, samples, exact fractions, zeros, Holm families, bootstrap units, iterations and seed. The receipt lists exactly eight generated outputs: the two HTMLs and six CSVs. This folder does not create a tag, GitHub Release or DOI; public promotion is separate.

## Rendering

Every executable Quarto cell has a descriptive label using the standard `#| label:` cell option. Two consecutive report runs are byte-identical, including both HTML files and the receipt. Both reports embed their resources. Generated HTML is retained exactly as emitted by the renderers, without post-processing.
