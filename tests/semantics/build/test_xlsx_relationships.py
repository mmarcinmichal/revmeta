"""Independent XLSX parity and adversarial OOXML relationship tests."""
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from openpyxl import load_workbook
from revmeta.semantics.mappings import _read_xlsx, SOURCE_COLUMNS
from revmeta.paths import VOCABULARY_INPUTS


class WorkbookParityTests(unittest.TestCase):
    def test_all_141_mapping_records_match_independent_openpyxl(self):
        source = VOCABULARY_INPUTS / "mappings.xlsx"
        book = load_workbook(source, read_only=True, data_only=False)
        self.assertEqual(book.sheetnames, ["mappings"])
        sheet = book["mappings"]
        reference = [["" if cell is None else str(cell) for cell in row]
                     for row in sheet.iter_rows(values_only=True)]
        self.assertEqual(reference[0], SOURCE_COLUMNS)
        self.assertEqual(len(reference), 142)
        self.assertEqual(_read_xlsx(source), reference)
        book.close()

    def test_unreferenced_sheet_is_rejected_instead_of_silently_read(self):
        source = VOCABULARY_INPUTS / "mappings.xlsx"
        with tempfile.TemporaryDirectory() as d:
            mutated = Path(d) / "spoofed.xlsx"
            with ZipFile(source) as original, ZipFile(mutated, "w") as archive:
                for item in original.infolist():
                    data = original.read(item.filename)
                    if item.filename == "xl/_rels/workbook.xml.rels":
                        root = ET.fromstring(data)
                        worksheet = next(r for r in root if r.get("Type", "").endswith("/worksheet"))
                        worksheet.set("Target", "worksheets/sheet2.xml")
                        data = ET.tostring(root, encoding="utf-8", xml_declaration=True)
                    archive.writestr(item.filename, data)
                archive.writestr("xl/worksheets/sheet2.xml",
                                 original.read("xl/worksheets/sheet1.xml"))
            with self.assertRaisesRegex(ValueError, "unreferenced worksheet"):
                _read_xlsx(mutated)


if __name__ == "__main__":
    unittest.main()
