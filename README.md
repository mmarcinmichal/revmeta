<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/icon-wordmark-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/icon-wordmark-light.png">
  <img src="assets/icon-wordmark-light.png" alt="RevMeta — Review Metadata" width="640">
</picture>

[![Validate](https://github.com/mmarcinmichal/revmeta/actions/workflows/validate.yml/badge.svg)](https://github.com/mmarcinmichal/revmeta/actions/workflows/validate.yml) [![Latest tag](https://img.shields.io/github/v/tag/mmarcinmichal/revmeta?sort=semver)](https://github.com/mmarcinmichal/revmeta/tags) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24743918.svg)](https://doi.org/10.5281/zenodo.24743918) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE) [![Python: >=3.12](https://img.shields.io/badge/Python-%3E%3D3.12-blue.svg)](pyproject.toml)

# RevMeta — Review Metadata

RevMeta is a controlled vocabulary and mapping resource for describing research review publications. It provides **102 SKOS concepts** grouped into **14 facets**, **938 Codebook guidance items**, and **141 reviewed SSSOM mapping decisions**: 107 links to external terms and 34 `NoTermFound` outcomes. A `NoTermFound` outcome indicates that no suitable counterpart was identified in the vocabularies examined; it does not imply that no equivalent exists elsewhere.

## Explore RevMeta

- [Browse the vocabulary](https://mmarcinmichal.github.io/revmeta/) — definitions and structured HTML documentation.
- [Persistent W3ID namespace](https://w3id.org/revmeta/) — registered identifiers resolving to the published human- or machine-readable representation (HTML, Turtle, or JSON-LD for the vocabulary).
- [User guide](docs/user/README.md) — concept definitions, coding guidance, decision states, mapping provenance, and illustrations.
- [Source data](resources/semantics/inputs/) — the registry, Codebook, and reviewed mapping table.
- [RDF and SSSOM exports](resources/semantics/outputs/) — Turtle, JSON-LD, SSSOM TSV/Turtle, alignments, decision states, and the [SHA-256 manifest](resources/semantics/outputs/manifest.json).

## Reproducibility

The vocabulary and its exports can be regenerated from the included source data using Python 3.12 or later:

```bash
python -m pip install -e ".[validation]"
python -m revmeta build --require-complete
```

Generated files and their checksums are listed in [`manifest.json`](resources/semantics/outputs/manifest.json).

## License and citation

RevMeta project-owned content is available under the [Apache License 2.0](LICENSE). See [`CITATION.cff`](CITATION.cff) for citation metadata.

The RDF uses the registered [`https://w3id.org/revmeta/`](https://w3id.org/revmeta/) persistent identifier namespace. Representative HTTP 303 redirects, destination HTTP 200 responses and correct content types were verified on 2026-11-16. W3ID registration does not imply a tagged GitHub Release, a DOI or independent scientific validation.
