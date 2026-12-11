# Changelog

This changelog describes changes to RevMeta for vocabulary users: terms, coding guidance, facets, mappings and published files, with migration notes. Public releases link their tag, release commit and version DOI.

## 3.0.0 — 2026-12-10

Version 3.0.0 follows 1.0.0; there is no 2.0.0.

- Public release commit: [`ba1a00f27027d0f0f59e1cd86812325c40dca03b`](https://github.com/mmarcinmichal/revmeta/commit/ba1a00f27027d0f0f59e1cd86812325c40dca03b), tagged [`v3.0.0`](https://github.com/mmarcinmichal/revmeta/releases/tag/v3.0.0).
- Version DOI: [10.5281/zenodo.25086877](https://doi.org/10.5281/zenodo.25086877), Zenodo record 25086877.

### Terms and facets

- All 102 terms and 14 facets keep their identifiers, labels, definitions, depths and facet membership. Facet definitions and tiers are unchanged.
- 13 facet boundaries now state the unit and scope of analysis.
- **Known limitation:** the Codebook definition of `SystematizedReviewDesign` now requires positive evidence of an intentionally selected, limited systematic approach, rather than an external judgment that a claimed systematic review is weak. The registry, and therefore the RDF and HTML definition, keep the 1.0.0 wording. The two definitions are to be reconciled in the next version.

### Coding guidance

- Guidance for 101 terms is reworked: Gates require affirmative evidence about the publication's own review, distinguish review design from synthesis method and publication function, and separate analyzed source objects from the review's contribution and produced artifacts.
- Clarified guidance on source roles, included document types, corpus composition, stage-qualified human/automated configurations, rapid execution, continuing update intent and explicit registration statements. New positive examples and near-miss negatives separate material evidence from labels, incidental mentions and silence. Examples are schematic or cite published sources; they are not an adjudicated annotation corpus.
- `CrossLayerLens` keeps its earlier REVIEW-only guidance and remains outside routine coding.
- Guidance items grow from 691 to 938: CODE WHEN 134 → 253; DO NOT CODE WHEN 193 → 208; boundary notes 155 → 185; positive examples 104 → 133; negative examples 105 → 159. These are counts of exported bullets, not only positive Gates.
- The Codebook opens with a short notation glossary (`OWN_REVIEW`, `INCLUDED_CORPUS`, `CENTRAL_TEXT` and others). It explains notation used in the guidance, adds no coding rules and is not exported as guidance items.

### Mappings

- No mapping changes. `mappings.xlsx`, `mappings.sssom.tsv`, `mappings.sssom.ttl`, `alignments.ttl` and `decision-states.ttl` are byte-identical to 1.0.0.

### Published files

- `vocabulary.ttl`, `vocabulary.jsonld` and `index.html` are regenerated from the new guidance and facet boundaries. [manifest.json](resources/semantics/outputs/manifest.json) records the current input and output hashes.

### Migration notes

- **Breaking change: guidance IRIs.** Guidance IRIs encode category and position, not identity. Compared with 1.0.0, 10 guidance IRIs disappear, 257 are new and 431 retained IRIs carry different text; the source-line reference of every item changes. Re-resolve stored guidance references against 3.0.0 rather than treating guidance IRIs as stable. Stable guidance identifiers are planned for a later version.
- **File paths.** Inputs moved from `resources/inputs/vocabulary/` to `resources/semantics/inputs/`, and generated files from `resources/outputs/vocabulary/` to `resources/semantics/outputs/`.

## 1.0.0 — 2026-12-02

- First public release of RevMeta: 102 terms in 14 facets, 691 coding guidance items, a separate scheme of seven decision states and 141 mapping records (107 concrete links and 34 `NoTermFound` outcomes).
- Public release commit: [`5049bda505c77486e9f3676ab9ccc26ca281b427`](https://github.com/mmarcinmichal/revmeta/commit/5049bda505c77486e9f3676ab9ccc26ca281b427), tagged [`v1.0.0`](https://github.com/mmarcinmichal/revmeta/releases/tag/v1.0.0).
- Version DOI: [10.5281/zenodo.24743918](https://doi.org/10.5281/zenodo.24743918), Zenodo record 24743918.
