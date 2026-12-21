"""Author, Creator, Last Modified By: Neil Mitchell."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import prepare_translation_review as review


class ReviewPacketTests(unittest.TestCase):
    def test_all_languages_exact_hashes_and_unreviewed_status(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            result = review.build(review.ROOT, target)
            self.assertEqual(len(result["Languages"]), 9)
            self.assertEqual(result["HumanReview"], "unreviewed")
            self.assertTrue(all(row["HumanReview"] == "unreviewed" for row in result["Languages"]))
            self.assertEqual(sum(len(row["Documents"]) for row in result["Languages"]), 27)
            for row in result["Languages"]:
                self.assertTrue((target / (row["Language"] + ".html")).is_file())
                for document in row["Documents"]:
                    self.assertEqual(document["SourceSha256"], review.sha(review.ROOT / document["Source"]))
                    self.assertEqual(document["TranslationSha256"], review.sha(review.ROOT / document["Translation"]))
            self.assertEqual(json.loads((target / "manifest.json").read_text(encoding="utf-8"))["Creator"], "Neil Mitchell")
            self.assertIn('name="last-modified-by" content="Neil Mitchell"', (target / "index.html").read_text(encoding="utf-8"))

    def test_escaped_source_cannot_run_in_review_page(self):
        original = review.translation.read
        def content(path):
            return original(path) + "<script>alert('test')</script>" if path.name == "README.md" else original(path)
        with tempfile.TemporaryDirectory() as directory, patch.object(review.translation, "read", side_effect=content):
            result = review.build(review.ROOT, Path(directory))
            page = (Path(directory) / "pt-BR.html").read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;", page)
            self.assertNotIn("<script>", page)
            self.assertFalse(result["Languages"][0]["Documents"][0]["AutomaticIntegrityCurrent"])

    def test_never_overwrites_generated_translation_sources(self):
        with self.assertRaisesRegex(ValueError, "separate review-output"):
            review.build(review.ROOT, review.ROOT / "docs/i18n/pt-BR")


if __name__ == "__main__":
    unittest.main()
