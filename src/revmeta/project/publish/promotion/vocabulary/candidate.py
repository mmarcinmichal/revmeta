"""Build a self-contained, offline RevMeta PUBLIC-CANDIDATE directory.

This is deliberately not a publication command: no GitHub writes, tags,
network calls, Pages deployment, DOI actions or release authorization.
Private history and development records are never copied.
"""
from __future__ import annotations
from revmeta.paths import ROOT, VOCABULARY_INPUTS_REL, VOCABULARY_OUTPUTS, VOCABULARY_OUTPUTS_REL

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from rdflib import Graph, RDF, URIRef
from rdflib.namespace import SKOS


# The product is defined by directories: a new tracked file in them is published
# without a project edit. Private exceptions are listed explicitly. Committed
# outputs are copied so the public tests can read them, then rebuilt and compared.
PRODUCT_DIRECTORIES = (
    "src/revmeta/semantics/", "tests/semantics/",
    VOCABULARY_INPUTS_REL.as_posix() + "/", VOCABULARY_OUTPUTS_REL.as_posix() + "/", "docs/user/",
)
PRIVATE_EXCEPTIONS = (
    "src/revmeta/semantics/analysis/",             # private analytical products
    "src/revmeta/semantics/check_committed_dist.py",  # private CI check, tested in tests/development/
    "tests/semantics/analysis/",
)
# Root files, the shared core and the project release code the public build needs,
# plus only the logo files the public README uses.
SHARED_FILES = (
    "VERSION", "LICENSE", "CITATION.cff", "CHANGELOG.md", "pyproject.toml", ".gitattributes",
    "src/revmeta/__init__.py", "src/revmeta/__main__.py",
    "src/revmeta/cli.py", "src/revmeta/paths.py",
    "src/revmeta/project/__init__.py", "src/revmeta/project/publish/__init__.py",
    "src/revmeta/project/publish/promotion/__init__.py",
    "src/revmeta/project/publish/promotion/vocabulary/__init__.py",
    "src/revmeta/project/publish/promotion/vocabulary/candidate.py",
    "src/revmeta/project/publish/release/__init__.py", "src/revmeta/project/publish/release/__main__.py",
    "src/revmeta/project/publish/release/cli.py",
    "src/revmeta/project/publish/release/pages.py", "src/revmeta/project/publish/release/w3id.py",
    "tests/__init__.py",
)
README_ASSETS = ("assets/icon-wordmark-light.png", "assets/icon-wordmark-dark.png")


def product_files(root: Path = ROOT) -> tuple[str, ...]:
    """Tracked files of the product directories, minus explicit private exceptions."""
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", *PRODUCT_DIRECTORIES],
        check=True, capture_output=True,
    ).stdout.decode("utf-8").split("\0")
    return tuple(sorted(
        name for name in listed
        if name and not name.startswith(PRIVATE_EXCEPTIONS)
    ))


ALLOWLIST = SHARED_FILES + README_ASSETS + product_files()
GENERATED_FILES = frozenset({
    'index.html', 'vocabulary.ttl', 'vocabulary.jsonld',
    'mappings.sssom.tsv', 'mappings.sssom.ttl', 'alignments.ttl', 'decision-states.ttl', 'manifest.json',
})
def product_counts(outputs: Path) -> dict[str, int]:
    """Count the built product, without reading or interpreting live inputs."""
    graph = Graph().parse(outputs / "vocabulary.ttl", format="turtle")
    with (outputs / "mappings.sssom.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader((line for line in source if not line.startswith("#")), delimiter="\t"))
    unmatched = sum(row["object_id"] == "sssom:NoTermFound" for row in rows)
    return {
        "concepts": len(set(graph.subjects(RDF.type, SKOS.Concept))),
        "facets": len(set(graph.subjects(RDF.type, SKOS.Collection))),
        "guidance": len(set(graph.subjects(RDF.type, URIRef("https://w3id.org/revmeta/CodingGuidanceItem")))),
        "mappings": len(rows), "linked": len(rows) - unmatched, "unmatched": unmatched,
    }


def public_readme(outputs: Path) -> str:
    """Render publication text from the staged product's actual counts."""
    counts = product_counts(outputs)
    return f"""<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{README_ASSETS[1]}">
  <source media="(prefers-color-scheme: light)" srcset="{README_ASSETS[0]}">
  <img src="{README_ASSETS[0]}" alt="RevMeta — Review Metadata" width="640">
</picture>

[![Validate](https://github.com/mmarcinmichal/revmeta/actions/workflows/validate.yml/badge.svg)](https://github.com/mmarcinmichal/revmeta/actions/workflows/validate.yml) [![Latest tag](https://img.shields.io/github/v/tag/mmarcinmichal/revmeta?sort=semver)](https://github.com/mmarcinmichal/revmeta/tags) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24743918.svg)](https://doi.org/10.5281/zenodo.24743918) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE) [![Python: >=3.12](https://img.shields.io/badge/Python-%3E%3D3.12-blue.svg)](pyproject.toml)

# RevMeta — Review Metadata

RevMeta is a controlled vocabulary and mapping resource for describing research review publications. It provides **{counts["concepts"]} SKOS concepts** grouped into **{counts["facets"]} facets**, **{counts["guidance"]} Codebook guidance items**, and **{counts["mappings"]} reviewed SSSOM mapping decisions**: {counts["linked"]} links to external terms and {counts["unmatched"]} `NoTermFound` outcomes. A `NoTermFound` outcome indicates that no suitable counterpart was identified in the vocabularies examined; it does not imply that no equivalent exists elsewhere.

## Explore RevMeta

- [Browse the vocabulary](https://mmarcinmichal.github.io/revmeta/) — definitions and structured HTML documentation.
- [Persistent W3ID namespace](https://w3id.org/revmeta/) — registered identifiers resolving to the published human- or machine-readable representation (HTML, Turtle, or JSON-LD for the vocabulary).
- [User guide](docs/user/README.md) — concept definitions, coding guidance, decision states, mapping provenance, and illustrations.
- [Source data]({VOCABULARY_INPUTS_REL.as_posix()}/) — the registry, Codebook, and reviewed mapping table.
- [RDF and SSSOM exports]({VOCABULARY_OUTPUTS_REL.as_posix()}/) — Turtle, JSON-LD, SSSOM TSV/Turtle, alignments, decision states, and the [SHA-256 manifest]({VOCABULARY_OUTPUTS_REL.as_posix()}/manifest.json).

## Reproducibility

The vocabulary and its exports can be regenerated from the included source data using Python 3.12 or later:

```bash
python -m pip install -e ".[validation]"
python -m revmeta build --require-complete
```

Generated files and their checksums are listed in [`manifest.json`]({VOCABULARY_OUTPUTS_REL.as_posix()}/manifest.json).

## License and citation

RevMeta project-owned content is available under the [Apache License 2.0](LICENSE). See [`CITATION.cff`](CITATION.cff) for citation metadata.

The RDF uses the registered [`https://w3id.org/revmeta/`](https://w3id.org/revmeta/) persistent identifier namespace. Representative HTTP 303 redirects, destination HTTP 200 responses and correct content types were verified on 2026-11-16. W3ID registration does not imply a tagged GitHub Release, a DOI or independent scientific validation.
"""


def check_destination(destination: Path) -> Path:
    resolved = destination.resolve()
    if resolved == ROOT or resolved.is_relative_to(ROOT):
        raise ValueError('Staging destination must be outside the private repository')
    if destination.exists() or destination.is_symlink():
        raise ValueError('Staging destination must not already exist')
    return resolved


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _run(command: list[str], cwd: Path, env: dict[str, str] | None = None) -> None:
    # Do not contaminate the audited candidate with interpreter bytecode caches.
    environment = os.environ.copy()
    if env is not None:
        environment.update(env)
    environment['PYTHONDONTWRITEBYTECODE'] = '1'
    subprocess.run(command, cwd=cwd, env=environment, check=True)


def _copy_allowlist(stage: Path) -> None:
    for name in ALLOWLIST:
        source = ROOT / name
        if not source.is_file() or source.is_symlink():
            raise ValueError(f'Missing or symlinked allowlisted source: {name}')
        destination = stage / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


def _verify(stage: Path, reference_dist: Path) -> None:
    private_dist = reference_dist
    stage_dist = stage / VOCABULARY_OUTPUTS_REL.as_posix()
    for directory in (private_dist, stage_dist):
        found = {p.name for p in directory.iterdir() if p.is_file()}
        if found != GENERATED_FILES:
            raise ValueError(f'Unexpected or missing generated artifacts in {directory}: {found}')
    manifest = json.loads((stage_dist / 'manifest.json').read_text(encoding='utf-8'))
    if (manifest.get('inputs_complete') is not True or
            manifest.get('status') != 'build-output' or
            'publication_authorized' in manifest):
        raise ValueError('Release staging requires a complete publication-neutral build')
    if set(manifest.get('output_sha256', {})) != GENERATED_FILES - {'manifest.json'}:
        raise ValueError('Manifest output list differs from eight-file contract')
    if set(manifest.get('source_sha256', {})) != {'registry', 'mappings', 'codebook'}:
        raise ValueError('Incomplete canonical source manifest')
    for name in ALLOWLIST[:]:
        if name.startswith(VOCABULARY_INPUTS_REL.as_posix() + '/') and _sha(stage / name) != _sha(ROOT / name):
            raise ValueError(f'Scientific source modified during staging: {name}')
    for file in GENERATED_FILES:
        if (stage_dist / file).read_bytes() != (private_dist / file).read_bytes():
            raise ValueError(f'Staging build differs from validated private dist: {file}')
    for name, digest in manifest['output_sha256'].items():
        if _sha(stage_dist / name) != digest:
            raise ValueError(f'Output manifest hash mismatch: {name}')
    for name, digest in manifest['source_sha256'].items():
        if _sha(stage / VOCABULARY_INPUTS_REL.as_posix() / {'registry':'registry.json', 'codebook':'codebook.md', 'mappings':'mappings.xlsx'}[name]) != digest:
            raise ValueError(f'Input manifest hash mismatch: {name}')
    actual = {p.relative_to(stage).as_posix()
              for p in stage.rglob('*') if p.is_file() or p.is_symlink()}
    expected = set(ALLOWLIST) | {'README.md'} | {VOCABULARY_OUTPUTS_REL.as_posix() + '/' + name for name in GENERATED_FILES}
    if actual != expected:
        raise ValueError(f'Unapproved public staging file paths: {actual ^ expected}')


def stage_release(destination: Path, reference_dist: Path | None = None) -> Path:
    target = check_destination(destination)
    # Work in a temporary dir. A failed build never publishes a partial candidate.
    with tempfile.TemporaryDirectory(prefix='revmeta-candidate-') as temporary:
        stage = Path(temporary) / 'candidate'
        stage.mkdir()
        _copy_allowlist(stage)
        env = os.environ.copy()
        env['PYTHONPATH'] = 'src'
        _run([sys.executable, '-m', 'unittest', 'discover',
              '-s', 'tests/semantics/build', '-v'], stage, env)
        _run([sys.executable, '-m', 'revmeta', 'build', '--require-complete'], stage, env)
        _run([sys.executable, '-m', 'pyshacl',
              '-s', 'src/revmeta/semantics/shapes/vocabulary.shacl.ttl', '-df', 'turtle',
              '-sf', 'turtle', (VOCABULARY_OUTPUTS_REL / 'vocabulary.ttl').as_posix()], stage)
        _run(['sssom', 'validate', (VOCABULARY_OUTPUTS_REL / 'mappings.sssom.tsv').as_posix()], stage)
        (stage / "README.md").write_text(public_readme(stage / VOCABULARY_OUTPUTS_REL), encoding="utf-8", newline="\n")
        _verify(stage, reference_dist if reference_dist is not None else VOCABULARY_OUTPUTS)
        shutil.copytree(stage, target)
    return target


def main() -> None:
    parser = argparse.ArgumentParser(
        description='Prepare a verified, allowlisted offline RevMeta candidate (NO publication)')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--reference-dist', type=Path,
                        help='Already validated clean build, for CI under controlled source changes')
    arguments = parser.parse_args()
    try:
        target = stage_release(arguments.output, arguments.reference_dist)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'BLOCKED: staging failed; nothing published: {exc}\n')
    print(f'Offline public CANDIDATE at {target}. No public operation was performed.')


if __name__ == '__main__':
    main()
