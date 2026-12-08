"""Repository data layout: file locations are separate from logical source identities.

All SHA-256 calculations use file *contents*; manifest keys are stable logical IDs.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VOCABULARY_CODE_REL = Path("src/revmeta/vocabulary")
RESOURCES = ROOT / "resources"
VOCABULARY_INPUTS_REL = Path("resources/vocabulary/inputs")
VOCABULARY_OUTPUTS_REL = Path("resources/vocabulary/outputs")
ANALYSIS_OUTPUTS_REL = Path("resources/analysis/outputs")
PROFILE_CONTRACTS_REL = Path("resources/profiles/contracts")
PROFILE_EXPERIMENTS_REL = Path("resources/profiles/experiments")
PROFILE_ARCHIVE_REL = Path("resources/profiles/archive")
EVIDENCE_PUBLICATIONS_REL = Path("resources/evidence/publications")
RETRIEVAL_EXPERIMENTS_REL = Path("resources/retrieval/experiments")
HISTORY_REL = Path("resources/history")
HISTORY_FROZEN_REL = HISTORY_REL / "frozen"
HISTORY_REVISIONS_REL = HISTORY_REL / "revisions"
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
HISTORY = ROOT / HISTORY_REL
HISTORY_FROZEN = ROOT / HISTORY_FROZEN_REL
HISTORY_REVISIONS = ROOT / HISTORY_REVISIONS_REL
REV3_CODEBOOK = ROOT / "docs/development/semantics/proposals/rev3/revmeta-codebook-102-consolidated-candidate.md"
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

# FROZEN_PATH: immutable Git names used only by explicitly frozen builders/history tests.
FROZEN_PATH_PUBLICATIONS = 'resources/evidence/publications/'
FROZEN_PATH_MODEL03_CONTRACT = 'resources/inputs/profiles/model02-positive-11-term-pack-v01-candidate.json'
FROZEN_PATH_MODEL03_INSTRUCTION = 'resources/inputs/profiles/model03-sem0015-annotator-instruction-v01.md'
FROZEN_PATH_MODEL03_STUDY = 'resources/inputs/profiles/model03-sem0015-frozen-study-v01.json'
FROZEN_PATH_MODEL03_QA_INSTRUCTION = 'resources/inputs/profiles/model03-sem0016-qa-annotator-instruction-v02.md'
FROZEN_PATH_MODEL03_QA_STUDY = 'resources/inputs/profiles/model03-sem0016-qa-rerun-frozen-study-v02.json'
FROZEN_PATH_REGISTRY = 'resources/inputs/vocabulary/registry.json'
FROZEN_PATH_REV3_CODEBOOK = 'docs/development/semantics/proposals/rev3/revmeta-codebook-102-consolidated-candidate.md'
FROZEN_PATH_SCALE97_CONTRACT = 'resources/inputs/profiles/profile-scale97-corpus-exclusivity-registration-v01-candidate.json'
FROZEN_PATH_SCALE97_INSTRUCTION = 'resources/inputs/profiles/scale97-gateonly-blind-annotator-instruction-v01.md'
FROZEN_PATH_SCALE97_STUDY = 'resources/inputs/profiles/scale97-two-model-agreement-prefreeze-v01.json'
FROZEN_PATH_REMOVED_SMOKE = "resources/outputs/profiles/scale97-archive-transport-smoke/EMPTY_ZIP_TEST_ONLY.zip"
FROZEN_PATH_COMPLETE_SCHEMA = "src/revmeta/profiles/complete.schema.json"
FROZEN_PATH_PROFILE_ENGINE = "src/revmeta/profiles/complete_profile.py"
FROZEN_PATH_MODEL03_BLIND_RULES = "docs/development/profiles/reports/PROF-006-model03-source-qa/MODEL03_SEM0015_BLIND_RULES_V01.md"
FROZEN_PATH_RETIRED_LINK_PREFIXES = (
    "src/revmeta/build/", "src/revmeta/release/",
    "src/revmeta/history/", "src/revmeta/analysis/",
    "resources/inputs/", "resources/outputs/", "scripts/model03/",
    "../contracts/", "../publication/", "../history/", "../revisions/", "../technical/",
    "contracts/C05-release.md", "revisions/README.md", "docs/development/history/",
    "../decisions/D0", "docs/development/decisions/D0", "decisions/D0",
    "agents/semantics.md", "agents/engineering.md", "agents/semantic-audit.md",
    "agents/technical-audit.md", "agents/engineering-retrieval.md",
    "agents/publication.md", "agents/publication-stream.md",
    "NOW.md", "PARKING.md", "backlog.md", "PROMPTS-sesja.md", "project-overview.md",
    "CHANGELOG.md",
    "profiles/PROTOCOL.md",
    "profiles/PREMISE_EVALUATION_V03.md",
    "profiles/COMPLETE_VECTOR_V01.md",
    "profiles/STATE_OBLIGATIONS_V02.md",
    "profiles/MODEL02_SCALABILITY_AUDIT_V01.md",
    "profiles/SEM0029_PROF020_SOURCE_ENTAILMENT_AUDIT_2026-11-19.md",
    "profiles/ab-v01/ATOMIC_CALIBRATION_V02.md",
    "profiles/calibration-round-1-of-3-results-2026-11-26.md",
    "profiles/owner-review-groups-2026-11-24.md",
    "../semantics/decisions/SEM-0015-model02-bounded-gate-interpretations.md",
    "../semantics/decisions/SEM-0010-hasReviewDesign-realized-design-scope.md",
)
