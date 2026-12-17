import json
import unittest
from pathlib import Path

from annotation_tool.annotator import suggest_label

ROOT = Path(__file__).resolve().parents[1]


class SuggestLabelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads((ROOT / "config" / "labels.json").read_text(encoding="utf-8"))

    def test_billing_keyword(self):
        label, reason = suggest_label("I need a refund for this payment.", self.config)
        self.assertEqual(label, "billing")
        self.assertIn("refund", reason)

    def test_account_access_phrase(self):
        label, _ = suggest_label("I cannot log in to my account.", self.config)
        self.assertEqual(label, "account_access")

    def test_default_label_when_no_keyword_matches(self):
        label, reason = suggest_label("Where can I find my order details?", self.config)
        self.assertEqual(label, "other")
        self.assertIn("No configured keywords matched", reason)

    def test_empty_text_uses_default(self):
        label, reason = suggest_label("   ", self.config)
        self.assertEqual(label, "other")
        self.assertIn("No text supplied", reason)


if __name__ == "__main__":
    unittest.main()
