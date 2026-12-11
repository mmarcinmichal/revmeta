"""The version does not depend on editable source-tree placement."""
import unittest
from importlib.metadata import PackageNotFoundError
from unittest.mock import patch
from revmeta.paths import project_version


class VersionTests(unittest.TestCase):
    def test_installed_distribution_metadata_wins(self):
        with patch("importlib.metadata.version", return_value="1.0.0"):
            self.assertEqual(project_version(), "1.0.0")

    def test_noneditable_package_not_unversioned(self):
        with patch("importlib.metadata.version", return_value="1.0.0"):
            self.assertNotEqual(project_version(), "unversioned")

    def test_missing_package_and_missing_version_fails_closed(self):
        with patch("importlib.metadata.version", side_effect=PackageNotFoundError("revmeta")):
            with patch("revmeta.paths.ROOT") as root:
                root.__truediv__.return_value.is_file.return_value = False
                with self.assertRaisesRegex(RuntimeError, "version unavailable"):
                    project_version()


if __name__ == "__main__":
    unittest.main()
