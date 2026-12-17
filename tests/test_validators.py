import unittest

from annotation_tool.validators import validate_records


class ValidateRecordsTests(unittest.TestCase):
    def setUp(self):
        self.guidelines = {
            "min_text_length": 5,
            "max_text_length": 30,
            "require_unique_record_ids": True,
        }
        self.labels = {"billing", "technical_support", "account_access", "general_feedback", "other"}

    def test_valid_record_has_no_issues(self):
        records = [{"record_id": "A1", "text": "Please refund my payment.", "label": "billing"}]
        self.assertEqual(validate_records(records, self.guidelines, self.labels), [[]])

    def test_missing_text_is_reported(self):
        records = [{"record_id": "A1", "text": "", "label": ""}]
        issues = validate_records(records, self.guidelines, self.labels)[0]
        self.assertIn("missing_text", {issue["code"] for issue in issues})

    def test_unknown_label_is_reported(self):
        records = [{"record_id": "A1", "text": "Please refund my payment.", "label": "payments"}]
        issues = validate_records(records, self.guidelines, self.labels)[0]
        self.assertIn("invalid_manual_label", {issue["code"] for issue in issues})

    def test_duplicate_ids_are_reported_on_each_duplicate(self):
        records = [
            {"record_id": "A1", "text": "Please refund my payment.", "label": "billing"},
            {"record_id": "A1", "text": "The app is broken today.", "label": "technical_support"},
        ]
        results = validate_records(records, self.guidelines, self.labels)
        for issues in results:
            self.assertIn("duplicate_record_id", {issue["code"] for issue in issues})


if __name__ == "__main__":
    unittest.main()
