"""REL03-N06/N07: full mapping tuples and both required license locations."""
from revmeta.paths import ROOT, VOCABULARY_OUTPUTS
from pathlib import Path
import tempfile
import unittest

from revmeta.semantics.verify_sssom import verify


OUTPUTS = VOCABULARY_OUTPUTS


class SssomPostfixTests(unittest.TestCase):
    def files(self, temp: Path):
        tsv = temp / "mappings.sssom.tsv"
        rdf = temp / "mappings.sssom.ttl"
        replay = temp / "replayed.tsv"
        tsv.write_bytes((OUTPUTS / tsv.name).read_bytes())
        rdf.write_bytes((OUTPUTS / rdf.name).read_bytes())
        replay.write_bytes(tsv.read_bytes())
        return tsv, rdf, replay

    def test_current_canonical_tsv_and_rdf_include_all_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(verify(*self.files(Path(tmp))),
                {"mapping_records": 141, "no_term_found": 34, "comments": 90})

    def test_missing_license_in_tsv_rejected_even_if_sssom_schema_accepts(self):
        with tempfile.TemporaryDirectory() as tmp:
            tsv, rdf, replay = self.files(Path(tmp))
            text = tsv.read_text(encoding="utf-8")
            tsv.write_text(text.replace(
                "# license: https://www.apache.org/licenses/LICENSE-2.0\n", ""
            ), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "mandatory SSSOM TSV license"):
                verify(tsv, rdf, replay)

    def test_rdf_missing_license_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tsv, rdf, replay = self.files(Path(tmp))
            text = rdf.read_text(encoding="utf-8")
            rdf.write_text(text.replace(
                "https://www.apache.org/licenses/LICENSE-2.0",
                "https://example.org/wrong-license"
            ), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "dcterms:license"):
                verify(tsv, rdf, replay)

    def test_reparsed_predicate_change_rejected_even_with_same_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            tsv, rdf, replay = self.files(Path(tmp))
            text = replay.read_text(encoding="utf-8")
            self.assertIn("skos:relatedMatch", text)
            replay.write_text(text.replace(
                "skos:relatedMatch", "skos:closeMatch", 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "full mapping tuples"):
                verify(tsv, rdf, replay)


if __name__ == "__main__":
    unittest.main()
