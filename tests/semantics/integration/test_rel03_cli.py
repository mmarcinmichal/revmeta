"""REL03-N04/N05 tests: real build entrypoint and actual-content provenance."""
from revmeta.paths import ROOT, VOCABULARY_INPUTS
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile, ZIP_DEFLATED

from rdflib import Graph, Literal
from revmeta.semantics.vocabulary import REV


INPUTS = VOCABULARY_INPUTS


class CliAuditRegressionTests(unittest.TestCase):
    def cli(self, *args: str, cwd: Path):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(ROOT / "src")
        return subprocess.run([sys.executable, "-m", "revmeta", "build", *args],
            cwd=cwd, env=env, text=True, capture_output=True)

    def test_missing_registry_and_mappings_fail_before_creating_output(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            out = directory / "out"
            result = self.cli("--registry", str(directory / "missing_registry.json"),
                "--output", str(out), cwd=directory)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("BLOCKED: authoritative registry.json", result.stderr)
            self.assertFalse(out.exists())

            result = self.cli("--mappings", str(directory / "missing_mappings.xlsx"),
                "--output", str(out), cwd=directory)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("BLOCKED: authoritative mappings.xlsx", result.stderr)
            self.assertFalse(out.exists())

    def test_explicit_partial_build_is_allowed_and_marked_incomplete(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            out = directory / "partial"
            result = self.cli("--mappings", str(directory / "missing.xlsx"),
                "--allow-partial", "--output", str(out), cwd=directory)
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            self.assertFalse(manifest["inputs_complete"])
            self.assertEqual(manifest["status"], "build-output")
            self.assertNotIn("publication_authorized", manifest)
            self.assertEqual(len(list(out.iterdir())), 5)

    def test_nonstandard_workbook_path_and_cwd_use_actual_source_sha(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            workbook = directory / "renamed-other-content.xlsx"
            # Repackage the exact source XML as a new XLSX byte sequence.
            # 141 reviewed rows remain identical but its content digest changes.
            with ZipFile(VOCABULARY_INPUTS / 'mappings.xlsx') as input_zip, ZipFile(
                workbook, "w", compression=ZIP_DEFLATED) as output_zip:
                for name in input_zip.namelist():
                    output_zip.writestr(name, input_zip.read(name))
            self.assertNotEqual(
                hashlib.sha256(workbook.read_bytes()).hexdigest(),
                hashlib.sha256((VOCABULARY_INPUTS / 'mappings.xlsx').read_bytes()).hexdigest())
            out = directory / "build"
            result = self.cli(
                "--registry", str(VOCABULARY_INPUTS / 'registry.json'),
                "--guide", str(VOCABULARY_INPUTS / 'codebook.md'),
                "--mappings", str(workbook),
                "--output", str(out), cwd=directory)
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
            digest = hashlib.sha256(workbook.read_bytes()).hexdigest()
            self.assertEqual(manifest["version"], (ROOT / "VERSION").read_text().strip())
            self.assertEqual(manifest["source_sha256"]["mappings"], digest)
            graph = Graph().parse(out / "vocabulary.ttl", format="turtle")
            self.assertIn((REV["source/mappings"], REV["sha256"], Literal(digest)), graph)
            self.assertEqual(len(list(out.iterdir())), 8)


if __name__ == "__main__":
    unittest.main()
