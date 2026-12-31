import tempfile
import unittest
from pathlib import Path

from atlas.catalogue import build_catalogue, parse_metadata, render_markdown


class CatalogueTests(unittest.TestCase):
    def test_parse_blueprint_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "demo"
            folder.mkdir()
            meta = folder / "blueprint.yaml"
            meta.write_text(
                "id: demo\ntitle: Demo Project\nsummary: A sufficiently long summary.\n"
                "difficulty: beginner\ntopics:\n  - Python\n  - Testing\n"
                "estimated_hours: 4\nprerequisites:\n  - None\ndeliverables:\n  - App\n"
                "verification:\n  - Tests pass\nreference_implementation: true\nstatus: reference-implementation\n",
                encoding="utf-8",
            )
            data = parse_metadata(meta)
            self.assertEqual(data["topics"], ["Python", "Testing"])
            self.assertIs(data["reference_implementation"], True)

    def test_catalogue_is_sorted_and_markdown_has_all_entries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for slug, title in (("zeta", "Zeta"), ("alpha", "Alpha")):
                folder = root / slug
                folder.mkdir()
                (folder / "blueprint.yaml").write_text(
                    f"id: {slug}\ntitle: {title}\nsummary: A sufficiently long summary.\n"
                    "difficulty: beginner\ntopics:\n  - Python\nestimated_hours: 2\n"
                    "prerequisites:\n  - None\ndeliverables:\n  - App\n"
                    "verification:\n  - Tests pass\nreference_implementation: false\nstatus: specification\n",
                    encoding="utf-8",
                )
            entries = build_catalogue(root)
            self.assertEqual([item["id"] for item in entries], ["alpha", "zeta"])
            rendered = render_markdown(entries)
            self.assertIn("Alpha", rendered)
            self.assertIn("Zeta", rendered)

    def test_unknown_field_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "blueprint.yaml"
            path.write_text("unexpected: value\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                parse_metadata(path)


if __name__ == "__main__":
    unittest.main()
