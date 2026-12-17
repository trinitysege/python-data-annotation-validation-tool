"""Application pipeline: read, suggest, validate and report."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from annotation_tool.annotator import suggest_label
from annotation_tool.io_utils import read_records, write_annotated_csv, write_json, write_text
from annotation_tool.report import build_summary, render_markdown_summary
from annotation_tool.validators import validate_records


def process_dataset(
    input_path: str | Path,
    output_dir: str | Path,
    label_config: dict[str, Any],
    guidelines: dict[str, Any],
) -> dict[str, Any]:
    """Process an annotation CSV and write annotated data plus reports."""
    records = read_records(input_path, guidelines["required_columns"])
    valid_labels = {label["name"].strip() for label in label_config["labels"]}
    issue_lists = validate_records(records, guidelines, valid_labels)
    output_rows: list[dict[str, Any]] = []

    for record, issue_details in zip(records, issue_lists):
        record_id = (record.get("record_id") or "").strip()
        text = (record.get("text") or "").strip()
        manual_label = (record.get("label") or "").strip()
        suggested_label, suggestion_reason = suggest_label(text, label_config)

        if manual_label in valid_labels:
            final_label = manual_label
            annotation_method = "manual"
        else:
            final_label = suggested_label
            annotation_method = "keyword_rule_suggestion"

        has_errors = any(issue["severity"] == "error" for issue in issue_details)
        if has_errors:
            status = "invalid"
        elif manual_label in valid_labels:
            status = "validated_manual"
        else:
            status = "needs_review"

        output_rows.append({
            "record_id": record_id,
            "text": text,
            "manual_label": manual_label,
            "suggested_label": suggested_label,
            "final_label": final_label,
            "status": status,
            "annotation_method": annotation_method,
            "issues": "; ".join(issue["message"] for issue in issue_details),
            "issue_details": issue_details,
            "suggestion_reason": suggestion_reason,
        })

    configured_labels = [label["name"].strip() for label in label_config["labels"]]
    summary = build_summary(output_rows, configured_labels)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    # The CSV is the review file; internal issue details are omitted from it.
    write_annotated_csv(destination / "annotated_records.csv", output_rows)
    write_json(destination / "summary.json", summary)
    write_text(destination / "summary.md", render_markdown_summary(summary))

    return summary
