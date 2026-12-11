"""Repository data layout: file locations are separate from logical source identities.

All SHA-256 calculations use file *contents*; manifest keys are stable logical IDs.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEMANTICS_CODE_REL = Path("src/revmeta/semantics")
RESOURCES = ROOT / "resources"
VOCABULARY_INPUTS_REL = Path("resources/semantics/inputs")
VOCABULARY_OUTPUTS_REL = Path("resources/semantics/outputs")
ANALYSIS_OUTPUTS_REL = Path("resources/semantics/analysis")
PROFILE_CONTRACTS_REL = Path("resources/profiles/contracts")
PROFILE_EXPERIMENTS_REL = Path("resources/profiles/experiments")
PROFILE_ARCHIVE_REL = Path("resources/profiles/archive")
EVIDENCE_PUBLICATIONS_REL = Path("resources/evidence/publications")
RETRIEVAL_EXPERIMENTS_REL = Path("resources/retrieval/experiments")
VOCABULARY_INPUTS = ROOT / VOCABULARY_INPUTS_REL
VOCABULARY_OUTPUTS = ROOT / VOCABULARY_OUTPUTS_REL
ANALYSIS_OUTPUTS = ROOT / ANALYSIS_OUTPUTS_REL
PROFILE_CONTRACTS = ROOT / PROFILE_CONTRACTS_REL
PROFILE_EXPERIMENTS = ROOT / PROFILE_EXPERIMENTS_REL
PROFILE_ARCHIVE = ROOT / PROFILE_ARCHIVE_REL
PROFILE_INDEX = PROFILE_EXPERIMENTS / "index.json"
EVIDENCE_PUBLICATIONS = ROOT / EVIDENCE_PUBLICATIONS_REL
RETRIEVAL_EXPERIMENTS = ROOT / RETRIEVAL_EXPERIMENTS_REL
RETRIEVAL_INDEX = RETRIEVAL_EXPERIMENTS / "index.json"
V3_CODEBOOK = ROOT / "docs/development/semantics/proposals/v3.0.0/revmeta-codebook-102-consolidated-candidate.md"
SOURCE_FILENAMES = {
    "registry": "registry.json",
    "codebook": "codebook.md",
    "mappings": "mappings.xlsx",
}


def vocabulary_sources(root: Path = ROOT) -> dict[str, Path]:
    directory = root / VOCABULARY_INPUTS_REL
    return {identifier: directory / filename for identifier, filename in SOURCE_FILENAMES.items()}


def project_version() -> str:
    """Resolve the installed distribution version, including non-editable wheels."""
    from importlib.metadata import PackageNotFoundError, version
    try:
        found = version("revmeta")
    except PackageNotFoundError:
        version_file = ROOT / "VERSION"
        if not version_file.is_file():
            raise RuntimeError("RevMeta version unavailable; refusing unversioned build")
        found = version_file.read_text(encoding="utf-8").strip()
    if not found:
        raise RuntimeError("RevMeta version is empty")
    return found
