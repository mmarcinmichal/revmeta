"""`revmeta semantics diff` against a small offline release archive (no network)."""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

from openpyxl import load_workbook

from revmeta.paths import ROOT, VOCABULARY_INPUTS
from revmeta.semantics.release_diff import (Inputs, export, main, mapping_diff, read_current_inputs,
                                            read_release_inputs, registry_diff)

NARRATIVE = "revmeta:hasReviewDesign.NarrativeReviewDesign"
CHANGED_EXAMPLE = "- Schematic, labeled: the methods identify a narrative review"
REMOVED_NEGATIVE = ("- A paper lacks systematic protocol details but offers no affirmative evidence "
                    "of a narrative review design.\n")


def _archive(files: dict[str, bytes], *directories: str) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for directory in directories:
            for name, data in files.items():
                info = tarfile.TarInfo(f"revmeta-1.0.0/{directory}/{name}")
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
    return buffer.getvalue()


def _base_files(work: Path) -> dict[str, bytes]:
    """Current inputs with one changed example, one removed negative, one registry and one mapping edit."""
    codebook = (VOCABULARY_INPUTS / "codebook.md").read_text(encoding="utf-8")
    assert codebook.count(CHANGED_EXAMPLE) == 1 and codebook.count(REMOVED_NEGATIVE) == 1
    codebook = codebook.replace(CHANGED_EXAMPLE, "- Schematic, labeled: an OLD example text", 1)
    codebook = codebook.replace(REMOVED_NEGATIVE, "", 1)
    registry = json.loads((VOCABULARY_INPUTS / "registry.json").read_text(encoding="utf-8"))
    registry["vocabulary_version"] = "1.0.0"
    workbook = load_workbook(VOCABULARY_INPUTS / "mappings.xlsx")
    workbook["mappings"]["J2"] = "old comment"
    workbook.save(work / "mappings.xlsx")
    return {"codebook.md": codebook.encode("utf-8"),
            "registry.json": json.dumps(registry, ensure_ascii=False).encode("utf-8"),
            "mappings.xlsx": (work / "mappings.xlsx").read_bytes()}


class ReleaseDiffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.work = Path(self.temp.name)
        self.archive = self.work / "v1.0.0.tar.gz"
        self.archive.write_bytes(_archive(_base_files(self.work), "resources/inputs/vocabulary"))

    def tearDown(self):
        self.temp.cleanup()

    def test_archive_input_directory_is_discovered(self):
        base = read_release_inputs(self.archive.read_bytes(), "v1.0.0")
        self.assertEqual(base.location, "resources/inputs/vocabulary")
        self.assertEqual(set(base.files), {"codebook.md", "registry.json", "mappings.xlsx"})
        with self.assertRaisesRegex(ValueError, "found 2"):
            read_release_inputs(_archive(base.files, "a", "b"), "v1.0.0")

    def test_report_summarizes_guidance_registry_and_mapping_changes(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            main(["diff", "--base", "v1.0.0", "--archive", str(self.archive)])
        text = output.getvalue()
        self.assertIn("v1.0.0 (resources/inputs/vocabulary) vs current (resources/semantics/inputs)", text)
        self.assertIn("- mappings.xlsx: changed", text)
        self.assertIn("- README.md: absent in base", text)
        self.assertIn(f"| {NARRATIVE} | positiveExample | 0 | 0 | 1 |", text)
        self.assertIn(f"| {NARRATIVE} | negativeExample | 1 | 0 | 0 |", text)
        self.assertIn("- terms with guidance changes: 1", text)
        self.assertIn("~ vocabulary_version: '1.0.0' -> '3.0.0'", text)
        self.assertIn("~ row 1.comment: 'old comment' -> ", text)
        self.assertIn("-- Schematic, labeled: an OLD example text", text)

    def test_registry_and_mapping_diffs_are_field_level(self):
        base = {"version": "1", "terms": [{"term": "a", "label": "A"}, {"term": "b", "label": "B"}]}
        current = {"version": "2", "terms": [{"term": "a", "label": "A2"}, {"term": "c", "label": "C"}]}
        self.assertEqual(registry_diff(base, current),
                         ["~ a.label: 'A' -> 'A2'", "- term b", "+ term c", "~ version: '1' -> '2'"])
        header = ["row_id", "comment"]
        self.assertEqual(mapping_diff([header, ["1", "x"], ["2", "y"]], [header, ["1", "z"], ["3", "w"]]),
                         ["~ row 1.comment: 'x' -> 'z'", "- row 2: {'row_id': '2', 'comment': 'y'}",
                          "+ row 3: {'row_id': '3', 'comment': 'w'}"])

    def test_export_writes_both_sides_with_same_names_outside_repository(self):
        base = read_release_inputs(self.archive.read_bytes(), "v1.0.0")
        current = read_current_inputs()
        written = export(base, current, self.work / "export")
        names = {"codebook.md", "registry.json", "mappings.xlsx", "mappings.csv"}
        self.assertEqual({p.name for p in written if p.parent.name == "base"}, names)
        self.assertEqual({p.name for p in written if p.parent.name == "current"}, names | {"README.md"})
        old = (self.work / "export/base/registry.json").read_text(encoding="utf-8").splitlines()
        new = (self.work / "export/current/registry.json").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(old), len(new))
        self.assertEqual([i for i, (a, b) in enumerate(zip(old, new)) if a != b], [2])
        csv_text = (self.work / "export/base/mappings.csv").read_text(encoding="utf-8")
        self.assertTrue(csv_text.startswith("row_id,subject_id,"))
        with self.assertRaisesRegex(ValueError, "outside the repository"):
            export(base, current, ROOT / "build" / "diff-export")
        with self.assertRaisesRegex(ValueError, "not empty"):
            export(base, current, self.work / "export")

    def test_current_inputs_require_all_three_files(self):
        with self.assertRaisesRegex(ValueError, "Missing current inputs"):
            read_current_inputs(self.work)
        self.assertIsInstance(read_current_inputs(), Inputs)


if __name__ == "__main__":
    unittest.main()
