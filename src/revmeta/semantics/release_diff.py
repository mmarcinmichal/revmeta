"""Compare a public RevMeta release's vocabulary inputs with the current inputs.

`revmeta semantics diff --base <tag>` downloads the tag's source archive into
memory, finds the one directory that holds the three canonical inputs (the path
differs between releases) and compares it with resources/semantics/inputs/.
Nothing is stored in the repository; `--export <dir>` writes both sides to a
directory outside it for a graphical diff tool.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
import difflib
import io
import json
from pathlib import Path, PurePosixPath
import re
import sys
import tarfile
import urllib.request

from revmeta.paths import ROOT, VOCABULARY_INPUTS
from revmeta.semantics.codebook import SECTION_PREDICATES, Codebook, parse_codebook
from revmeta.semantics.mappings import _read_xlsx

REPOSITORY = "mmarcinmichal/revmeta"
ARCHIVE_URL = "https://codeload.github.com/{repository}/tar.gz/refs/tags/{tag}"
REQUIRED = ("codebook.md", "registry.json", "mappings.xlsx")
OPTIONAL = ("README.md",)
ROLES = tuple(role for _, role in SECTION_PREDICATES)
SAFE_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._/-]*")


@dataclass(frozen=True)
class Inputs:
    """One side of the comparison: input file bytes and where they were found."""
    label: str
    location: str
    files: dict[str, bytes]


def download_archive(tag: str, repository: str = REPOSITORY) -> bytes:
    """Return the public tag's source archive (tar.gz) as bytes."""
    if not SAFE_NAME.fullmatch(tag) or not SAFE_NAME.fullmatch(repository):
        raise ValueError(f"Unsafe tag or repository name: {tag!r}, {repository!r}")
    url = ARCHIVE_URL.format(repository=repository, tag=tag)
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def read_release_inputs(archive: bytes, label: str) -> Inputs:
    """Find the single directory with all three inputs in a release archive."""
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        members = {PurePosixPath(m.name): m for m in tar.getmembers() if m.isfile()}
        by_dir: dict[PurePosixPath, set[str]] = {}
        for path in members:
            by_dir.setdefault(path.parent, set()).add(path.name)
        found = [d for d, names in by_dir.items() if set(REQUIRED) <= names]
        if len(found) != 1:
            raise ValueError(f"Expected one input directory in the {label} archive, found {len(found)}")
        directory = found[0]
        files = {name: tar.extractfile(members[directory / name]).read()
                 for name in REQUIRED + OPTIONAL if name in by_dir[directory]}
    # Archive paths start with "<repository>-<version>/"; report the repository path.
    location = PurePosixPath(*directory.parts[1:]).as_posix()
    return Inputs(label, location, files)


def read_current_inputs(directory: Path = VOCABULARY_INPUTS) -> Inputs:
    """Read the current canonical inputs (and README, if present)."""
    files = {name: (directory / name).read_bytes()
             for name in REQUIRED + OPTIONAL if (directory / name).is_file()}
    missing = set(REQUIRED) - set(files)
    if missing:
        raise ValueError(f"Missing current inputs: {sorted(missing)}")
    try:
        location = directory.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        location = str(directory)
    return Inputs("current", location, files)


def text_diff(base: bytes, current: bytes, name: str) -> list[str]:
    """Unified diff of two UTF-8 text files."""
    return list(difflib.unified_diff(
        base.decode("utf-8").splitlines(), current.decode("utf-8").splitlines(),
        fromfile=f"base/{name}", tofile=f"current/{name}", lineterm=""))


def registry_diff(base: dict, current: dict) -> list[str]:
    """Field-level differences: metadata fields, then terms keyed by identifier."""
    lines = _field_changes("", {k: v for k, v in base.items() if k != "terms"},
                           {k: v for k, v in current.items() if k != "terms"})
    old_terms = {t["term"]: t for t in base.get("terms", [])}
    new_terms = {t["term"]: t for t in current.get("terms", [])}
    for term in old_terms.keys() - new_terms.keys():
        lines.append(f"- term {term}")
    for term in new_terms.keys() - old_terms.keys():
        lines.append(f"+ term {term}")
    for term in [t for t in new_terms if t in old_terms]:
        lines += _field_changes(term + ".", old_terms[term], new_terms[term])
    return sorted(lines, key=lambda line: line[2:])


def _field_changes(prefix: str, old: dict, new: dict) -> list[str]:
    lines = [f"- {prefix}{key}: {old[key]!r}" for key in old.keys() - new.keys()]
    lines += [f"+ {prefix}{key}: {new[key]!r}" for key in new.keys() - old.keys()]
    lines += [f"~ {prefix}{key}: {old[key]!r} -> {new[key]!r}"
              for key in old.keys() & new.keys() if old[key] != new[key]]
    return lines


def mapping_table(xlsx: bytes) -> list[list[str]]:
    """Read the mapping workbook's single sheet as a header plus rows."""
    return _read_xlsx(io.BytesIO(xlsx))


def mapping_diff(base: list[list[str]], current: list[list[str]]) -> list[str]:
    """Row-level differences keyed by row_id, with changed fields named."""
    lines = []
    if base[0] != current[0]:
        lines.append(f"~ header: {base[0]} -> {current[0]}")
    old = _rows_by_id(base)
    new = _rows_by_id(current)
    lines += [f"- row {key}: {old[key]}" for key in old.keys() - new.keys()]
    lines += [f"+ row {key}: {new[key]}" for key in new.keys() - old.keys()]
    for key in old.keys() & new.keys():
        for field in [f for f in new[key] if old[key].get(f) != new[key][f]]:
            lines.append(f"~ row {key}.{field}: {old[key].get(field)!r} -> {new[key][field]!r}")
    return sorted(lines, key=lambda line: line[2:])


def _rows_by_id(table: list[list[str]]) -> dict[str, dict[str, str]]:
    header = table[0]
    if "row_id" not in header:
        raise ValueError("Mapping table has no row_id column")
    rows = [dict(zip(header, row)) for row in table[1:]]
    return {row["row_id"]: row for row in rows}


def parse_any_codebook(data: bytes) -> Codebook:
    """Parse a current or earlier released Codebook (no fixed item counts)."""
    return parse_codebook(data.decode("utf-8"), expected_counts=None)


def guidance_summary(base: Codebook, current: Codebook) -> list[tuple[str, str, int, int, int]]:
    """Per term and guidance category: (term, role, added, removed, changed) items.

    Items are aligned by text in source order: unchanged texts match, a replaced
    run counts its overlap as changed and the remainder as added or removed.
    """
    old, new = base.terms, current.terms
    rows = []
    for term in list(new) + [t for t in old if t not in new]:
        for role in ROLES:
            a = [i.text for i in old[term].sections[role]] if term in old else []
            b = [i.text for i in new[term].sections[role]] if term in new else []
            added = removed = changed = 0
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                overlap = min(i2 - i1, j2 - j1) if tag == "replace" else 0
                changed += overlap
                removed += (i2 - i1) - overlap if tag in ("replace", "delete") else 0
                added += (j2 - j1) - overlap if tag in ("replace", "insert") else 0
            if added or removed or changed:
                rows.append((term, role, added, removed, changed))
    return rows


def attribute_changes(base: Codebook, current: Codebook) -> list[str]:
    """Changed facet labels/tiers/definitions/boundaries and term labels/depths/definitions."""
    lines = []
    for kind, old, new, attrs in (("facet", base.facets, current.facets, ("label", "tier", "definition", "boundary")),
                                  ("term", base.terms, current.terms, ("label", "depth", "definition"))):
        for identifier in [i for i in new if i in old]:
            lines += [f"~ {kind} {identifier}.{attr}" for attr in attrs
                      if getattr(old[identifier], attr) != getattr(new[identifier], attr)]
        lines += [f"- {kind} {i}" for i in old if i not in new]
        lines += [f"+ {kind} {i}" for i in new if i not in old]
    return lines


def report(base: Inputs, current: Inputs) -> str:
    """Render the summary, then the guidance, registry, mapping and text diffs."""
    old_book = parse_any_codebook(base.files["codebook.md"])
    new_book = parse_any_codebook(current.files["codebook.md"])
    guidance = guidance_summary(old_book, new_book)
    attributes = attribute_changes(old_book, new_book)
    registry = registry_diff(json.loads(base.files["registry.json"]),
                             json.loads(current.files["registry.json"]))
    mappings = mapping_diff(mapping_table(base.files["mappings.xlsx"]),
                            mapping_table(current.files["mappings.xlsx"]))
    old_counts, new_counts = old_book.rule_counts, new_book.rule_counts

    out = [f"# RevMeta inputs: {base.label} ({base.location}) vs current ({current.location})", "",
           "## Summary", ""]
    for name in REQUIRED + OPTIONAL:
        out.append(f"- {name}: {_file_state(base.files.get(name), current.files.get(name))}")
    out += ["", "| Category | base | current | added | removed | changed |", "| --- | --- | --- | --- | --- | --- |"]
    for role in ROLES:
        totals = [sum(r[i] for r in guidance if r[1] == role) for i in (2, 3, 4)]
        out.append(f"| {role} | {old_counts[role]} | {new_counts[role]} | " + " | ".join(map(str, totals)) + " |")
    out += ["", f"- terms with guidance changes: {len({r[0] for r in guidance})}",
            f"- Codebook facet/term attribute changes: {len(attributes)}",
            f"- registry field changes: {len(registry)}", f"- mapping row changes: {len(mappings)}",
            "", "## Guidance changes by term", "",
            "| Term | Category | added | removed | changed |", "| --- | --- | --- | --- | --- |"]
    out += [f"| {t} | {role} | {a} | {r} | {c} |" for t, role, a, r, c in guidance]
    out += ["", "## Codebook facet and term attributes", "", *(attributes or ["(no differences)"]),
            "", "## Registry", "", *(registry or ["(no differences)"]),
            "", "## Mappings", "", *(mappings or ["(no differences)"]),
            "", "## Codebook", "", *(text_diff(base.files["codebook.md"], current.files["codebook.md"], "codebook.md")
                                    or ["(no differences)"])]
    if "README.md" in base.files and "README.md" in current.files:
        out += ["", "## Inputs README", "",
                *(text_diff(base.files["README.md"], current.files["README.md"], "README.md") or ["(no differences)"])]
    return "\n".join(out) + "\n"


def _file_state(old: bytes | None, new: bytes | None) -> str:
    if old is None and new is None:
        return "absent on both sides"
    if old is None or new is None:
        return "absent in base" if old is None else "absent in current"
    return "identical" if old == new else "changed"


def export(base: Inputs, current: Inputs, target: Path) -> list[Path]:
    """Write base/ and current/ side by side outside the repository."""
    target = target.resolve()
    if target == ROOT.resolve() or ROOT.resolve() in target.parents:
        raise ValueError("Export directory must be outside the repository")
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"Export directory is not empty: {target}")
    written = []
    for side in (base, current):
        folder = target / ("base" if side is base else "current")
        folder.mkdir(parents=True)
        files = dict(side.files)
        # One serializer for both sides, so only content differences remain.
        files["registry.json"] = (json.dumps(json.loads(files["registry.json"]), indent=2,
                                             ensure_ascii=False) + "\n").encode("utf-8")
        buffer = io.StringIO()
        csv.writer(buffer, lineterminator="\n").writerows(mapping_table(side.files["mappings.xlsx"]))
        files["mappings.csv"] = buffer.getvalue().encode("utf-8")
        for name, data in sorted(files.items()):
            (folder / name).write_bytes(data)
            written.append(folder / name)
    return written


def main(argv: list[str] | None = None) -> None:
    """Entry point for `revmeta semantics ...`."""
    parser = argparse.ArgumentParser(prog="revmeta semantics")
    commands = parser.add_subparsers(dest="command", required=True)
    diff = commands.add_parser("diff", help="Compare a public release's inputs with the current inputs")
    diff.add_argument("--base", required=True, help="Public release tag, e.g. v1.0.0")
    diff.add_argument("--repository", default=REPOSITORY, help="Public GitHub repository (owner/name)")
    diff.add_argument("--archive", type=Path, help="Use a downloaded tag archive (tar.gz) instead of the network")
    diff.add_argument("--inputs", type=Path, default=VOCABULARY_INPUTS, help=argparse.SUPPRESS)
    diff.add_argument("--export", type=Path, help="Write base/ and current/ to this directory outside the repository")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Codebook text is not limited to the console code page.

    archive = args.archive.read_bytes() if args.archive else download_archive(args.base, args.repository)
    base = read_release_inputs(archive, args.base)
    current = read_current_inputs(args.inputs)
    sys.stdout.write(report(base, current))
    if args.export:
        for path in export(base, current, args.export):
            print("Exported:", path)
