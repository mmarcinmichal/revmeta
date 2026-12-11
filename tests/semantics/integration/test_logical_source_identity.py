"""A source's identity and SHA-256 must be invariant to its physical path."""
from revmeta.paths import ROOT, VOCABULARY_INPUTS
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from revmeta.semantics.manifest import write_manifest
from revmeta.semantics.vocabulary import build


CANON = VOCABULARY_INPUTS


class LogicalIdentityTests(unittest.TestCase):
    def test_manifest_ids_not_physical_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for directory in (root / "path_a", root / "other" / "path_b"):
                directory.mkdir(parents=True)
                targets = {}
                for identifier, filename in (("registry", "registry.json"),
                                             ("codebook", "codebook.md"),
                                             ("mappings", "mappings.xlsx")):
                    dest = directory / filename
                    dest.write_bytes((CANON / filename).read_bytes())
                    targets[identifier] = dest
                out = directory / "vocabulary.ttl"
                out.write_text("unchanged\n", encoding="utf-8")
                write_manifest(targets, [out], directory / "manifest.json",
                               ROOT / "VERSION")
            one = (root / "path_a/manifest.json").read_bytes()
            two = (root / "other/path_b/manifest.json").read_bytes()
            self.assertEqual(one, two)
            metadata = json.loads(one)
            self.assertEqual(set(metadata["source_sha256"]), {"registry", "codebook", "mappings"})
            self.assertEqual(metadata["source_identity_scheme"], "logical-id-v1")
            for identifier, name in (("registry", "registry.json"),
                                     ("codebook", "codebook.md"),
                                     ("mappings", "mappings.xlsx")):
                self.assertEqual(metadata["source_sha256"][identifier],
                                 hashlib.sha256((CANON / name).read_bytes()).hexdigest())

    def test_rdf_bytes_unchanged_by_relocation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            for where in (base / "one", base / "two"):
                where.mkdir()
                for name in ("registry.json", "codebook.md", "mappings.xlsx"):
                    (where / name).write_bytes((CANON / name).read_bytes())
            a = build(base / "one/registry.json", base / "A")
            b = build(base / "two/registry.json", base / "B")
            self.assertEqual([x.read_bytes() for x in a], [x.read_bytes() for x in b])


if __name__ == "__main__":
    unittest.main()
