"""Portable Codebook source checks; independent from private source history."""
from revmeta.paths import ROOT, VOCABULARY_INPUTS
import json
import unittest
from pathlib import Path


class CanonicalCodebookTests(unittest.TestCase):
    def test_current_codebook_covers_all_102_terms(self):
        registry = json.loads((VOCABULARY_INPUTS / 'registry.json').read_text(encoding="utf-8"))
        guide = (VOCABULARY_INPUTS / 'codebook.md').read_text(encoding="utf-8")
        self.assertEqual(len(registry["terms"]), 102)
        self.assertEqual(guide.count("**CODE WHEN**"), 102)
        self.assertEqual(guide.count("**DO NOT CODE WHEN**"), 102)
        for term in registry["terms"]:
            with self.subTest(term=term["term"]):
                self.assertIn(f"`{term['term']}`", guide)


if __name__ == "__main__":
    unittest.main()
