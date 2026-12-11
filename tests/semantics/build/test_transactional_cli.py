"""Regression tests: fail-closed staging and safe promotion of build outputs."""
import json
import tempfile
import unittest
from pathlib import Path
from zipfile import BadZipFile

from revmeta.semantics.cli import main
from revmeta.paths import VOCABULARY_OUTPUTS


class TransactionalBuildTests(unittest.TestCase):
    def test_invalid_present_xlsx_cannot_modify_existing_output(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            output = root / "dist"
            output.mkdir()
            sentinel = output / "sentinel.txt"
            sentinel.write_text("unchanged", encoding="utf-8")
            invalid = root / "mappings.xlsx"
            invalid.write_bytes(b"not-a-valid-zip")
            with self.assertRaises(BadZipFile):
                main(["--mappings", str(invalid), "--output", str(output)])
            self.assertEqual(sorted(p.name for p in output.iterdir()), ["sentinel.txt"])
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "unchanged")

    def test_clean_complete_build_promotes_repeatable_eight(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            output = root / "dist"
            second = root / "second"
            output.mkdir()
            (output / "stale.txt").write_text("stale", encoding="utf-8")
            main(["--require-complete", "--output", str(output)])
            main(["--require-complete", "--output", str(second)])
            actual = {p.name: p.read_bytes() for p in output.iterdir() if p.is_file()}
            repeated = {p.name: p.read_bytes() for p in second.iterdir() if p.is_file()}
            canonical_names = {p.name for p in VOCABULARY_OUTPUTS.iterdir() if p.is_file()}
            self.assertEqual(set(actual), canonical_names)
            self.assertEqual(len(actual), 8)
            self.assertEqual(actual, repeated)

    def test_partial_build_cannot_replace_populated_output(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            output = root / "dist"
            output.mkdir()
            (output / "stale").write_text("keep", encoding="utf-8")
            missing = root / "missing.xlsx"
            with self.assertRaisesRegex(SystemExit, "partial build cannot replace"):
                main(["--allow-partial", "--mappings", str(missing), "--output", str(output)])
            self.assertEqual((output / "stale").read_text(), "keep")

    def test_clean_vocabulary_outputs_use_lf_and_match_committed_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "clean"
            main(["--require-complete", "--output", str(output)])
            expected = {path.name for path in VOCABULARY_OUTPUTS.iterdir() if path.is_file()}
            self.assertEqual(len(expected), 8)
            self.assertEqual({path.name for path in output.iterdir()}, expected)
            for name in sorted(expected):
                with self.subTest(artifact=name):
                    actual = (output / name).read_bytes()
                    self.assertNotIn(b"\r", actual)
                    self.assertEqual(actual, (VOCABULARY_OUTPUTS / name).read_bytes())

    def test_partial_build_in_new_output_has_no_mapping_leftovers(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            output = root / "new-dist"
            missing = root / "missing.xlsx"
            main(["--allow-partial", "--mappings", str(missing), "--output", str(output)])
            self.assertEqual({p.name for p in output.iterdir()},
                             {"vocabulary.ttl", "vocabulary.jsonld",
                              "decision-states.ttl", "index.html", "manifest.json"})
            self.assertIs(json.loads((output / "manifest.json").read_text())["inputs_complete"], False)


if __name__ == "__main__":
    unittest.main()
