"""Current portable sources use only the RevMeta identity, not former resource names."""
from revmeta.paths import ROOT, VOCABULARY_INPUTS
import hashlib
import json
import re
import unittest
from pathlib import Path

from revmeta.semantics.mappings import load_mapping_rows
from revmeta.semantics.codebook import parse_codebook, EXPECTED_COUNTS


OBSOLETE = re.compile(r"\bRSP\b|rsp[-_:]|RSP_")


class RevMetaSourceIdentityTests(unittest.TestCase):
    def test_current_registry_and_codebook_have_no_obsolete_identity(self):
        registry_file = VOCABULARY_INPUTS / 'registry.json'
        codebook_file = VOCABULARY_INPUTS / 'codebook.md'
        registry_text = registry_file.read_text(encoding="utf-8")
        codebook_text = codebook_file.read_text(encoding="utf-8")
        self.assertIsNone(OBSOLETE.search(registry_text))
        self.assertIsNone(OBSOLETE.search(codebook_text))
        registry = json.loads(registry_text)
        self.assertEqual(registry["registry_id"], "revmeta-102-terms-3.0.0")
        self.assertEqual(registry["source_reference_filename"], "codebook.md")
        self.assertEqual(registry["source_reference_sha256"],
                         hashlib.sha256(codebook_file.read_bytes()).hexdigest())
        self.assertEqual(parse_codebook(codebook_file).rule_counts, EXPECTED_COUNTS)

    def test_mapping_comments_have_no_predecessor_branding(self):
        registry = json.loads((VOCABULARY_INPUTS / 'registry.json').read_text(encoding="utf-8"))
        records = load_mapping_rows(VOCABULARY_INPUTS / 'mappings.xlsx', registry)
        self.assertEqual(len(records), 141)
        self.assertEqual(sum(x["object_id"] == "sssom:NoTermFound" for x in records), 34)
        self.assertEqual(sum(bool(x["comment"]) for x in records), 90)
        for row in records:
            with self.subTest(row=row["row_id"]):
                self.assertIsNone(OBSOLETE.search(row["comment"]))

    def test_user_guide_has_current_identity_and_links_source_manifest(self):
        guide = (ROOT / "docs/user/README.md").read_text(encoding="utf-8")
        self.assertIsNone(OBSOLETE.search(guide))
        self.assertIn("3.0.0", guide)
        self.assertIn("../../resources/semantics/outputs/manifest.json", guide)
        for name in ("registry.json", "codebook.md", "mappings.xlsx"):
            digest = hashlib.sha256((VOCABULARY_INPUTS / name).read_bytes()).hexdigest()
            self.assertNotIn(digest, guide)


if __name__ == "__main__":
    unittest.main()
