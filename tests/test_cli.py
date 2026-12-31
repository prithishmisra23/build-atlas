import tempfile
import unittest
from pathlib import Path
from atlas.cli import SLUG, validate

class AtlasCliTests(unittest.TestCase):
    def test_slug_policy(self):
        self.assertTrue(SLUG.fullmatch("distributed-job-queue"))
        self.assertFalse(SLUG.fullmatch("Bad_Name"))
        self.assertFalse(SLUG.fullmatch("two--hyphens"))

    def test_missing_blueprint_directory_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate(Path(tmp) / "missing")
            self.assertTrue(any("not a blueprint directory" in item for item in errors))

    def test_empty_required_file_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "sample"
            folder.mkdir()
            for name in ("blueprint.yaml", "problem.md", "product-spec.md", "architecture.md", "implementation.md", "verification.md", "failure-lab.md", "extensions.md", "ship-checklist.md"):
                (folder / name).write_text("", encoding="utf-8")
            errors = validate(folder)
            self.assertTrue(any("empty required file" in item for item in errors))

if __name__ == "__main__":
    unittest.main()
