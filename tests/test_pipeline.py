import json
import tempfile
import unittest
from pathlib import Path

from annotation_tool.pipeline import process_dataset

ROOT = Path(__file__).resolve().parents[1]


class PipelineTests(unittest.TestCase):
    def test_pipeline_writes_all_outputs_and_requires_review_for_suggestions(self):
        labels = json.loads((ROOT / "config" / "labels.json").read_text(encoding="utf-8"))
        guidelines = json.loads((ROOT / "config" / "guidelines.json").read_text(encoding="utf-8"))
        input_path = ROOT / "data" / "input" / "clean_sample_records.csv"

        with tempfile.TemporaryDirectory() as temp_dir:
            summary = process_dataset(input_path, temp_dir, labels, guidelines)
            output_dir = Path(temp_dir)
            self.assertTrue((output_dir / "annotated_records.csv").exists())
            self.assertTrue((output_dir / "summary.json").exists())
            self.assertTrue((output_dir / "summary.md").exists())
            self.assertEqual(summary["total_records"], 5)
            self.assertGreater(summary["status_counts"]["validated_manual"], 0)
            self.assertGreater(summary["status_counts"]["needs_review"], 0)


if __name__ == "__main__":
    unittest.main()
