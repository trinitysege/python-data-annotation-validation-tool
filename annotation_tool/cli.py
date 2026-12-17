"""Command-line interface."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from annotation_tool import __version__
from annotation_tool.config import ConfigurationError, load_guidelines, load_labels
from annotation_tool.pipeline import process_dataset

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="annotation-tool",
        description="Suggest text labels, validate annotation records and create QA reports.",
    )
    parser.add_argument("--version", action="version", version=f"annotation-tool {__version__}")
    parser.add_argument("--input", default=str(PROJECT_ROOT / "data" / "input" / "sample_records.csv"), help="Path to input CSV (default: sample dataset).")
    parser.add_argument("--output-dir", default=str(PROJECT_ROOT / "data" / "output"), help="Directory for generated output files.")
    parser.add_argument("--labels", default=str(PROJECT_ROOT / "config" / "labels.json"), help="Path to label definitions JSON.")
    parser.add_argument("--guidelines", default=str(PROJECT_ROOT / "config" / "guidelines.json"), help="Path to annotation guidelines JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        label_config = load_labels(args.labels)
        guidelines = load_guidelines(args.guidelines)
        summary = process_dataset(args.input, args.output_dir, label_config, guidelines)
    except (ConfigurationError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    output_dir = Path(args.output_dir).resolve()
    print("\nAnnotation run completed.\n")
    print(f"Total records:       {summary['total_records']}")
    print(f"Validated manual:    {summary['status_counts']['validated_manual']}")
    print(f"Needs review:        {summary['status_counts']['needs_review']}")
    print(f"Invalid records:     {summary['status_counts']['invalid']}")
    print(f"\nOutput files saved to: {output_dir}")
    print("  - annotated_records.csv")
    print("  - summary.json")
    print("  - summary.md")
    print("\nReminder: review every rule-based suggestion before treating it as a final annotation.")
    return 0
