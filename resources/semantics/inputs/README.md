# RevMeta source inputs

These three files are the authoritative sources of the RevMeta vocabulary. Every published artifact in [`../outputs/`](../outputs/) is generated from them; the generated files are never edited by hand.

| File | What it contains |
| --- | --- |
| `registry.json` | The controlled terms: identifiers, labels, definitions, depths and facet membership, plus the vocabulary version and the fingerprint of the Codebook the registry was checked against. |
| `codebook.md` | The coding guidance. A short introduction and notation glossary come first; then each facet with its definition and boundary, and each term with CODE WHEN and DO NOT CODE WHEN rules, boundary notes, and positive and negative examples. |
| `mappings.xlsx` | The curated mapping records to external vocabularies, one row per record: subject term, predicate, target, justification, tool, reviewer and comment. Records where no suitable target was found are kept as unmatched outcomes. |

## How the outputs are built

From the repository root:

```bash
python -m pip install -e ".[validation]"
python -m revmeta build --require-complete
```

The build reads the three inputs and writes eight deterministic files to `resources/semantics/outputs/`: the SKOS vocabulary in Turtle and JSON-LD (with every Codebook guidance item), the decision-state scheme, SSSOM mappings in TSV and RDF, the concrete SKOS alignments, the HTML documentation and `manifest.json`. The manifest records the SHA-256 of every input and output, so a rebuilt copy can be compared byte for byte. The build fails if the Codebook is missing or cannot be parsed; without the mappings workbook the result is incomplete and not release-ready.

Term, facet, guidance-item and mapping counts are given in the generated [manifest](../outputs/manifest.json) and the [user guide](../../../docs/user/README.md).

## More information

- [User guide](../../../docs/user/README.md): building and validating the artifacts, reading the Codebook, the seven decision states and how to interpret the mappings.
- [Changelog](../../../CHANGELOG.md): what changed in each version, with migration notes.
