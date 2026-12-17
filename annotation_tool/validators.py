"""Record-level validation against the annotation guidelines."""

from __future__ import annotations

from collections import Counter
from typing import Any


def validate_records(
    records: list[dict[str, str]],
    guidelines: dict[str, Any],
    valid_labels: set[str],
) -> list[list[dict[str, str]]]:
    """Return a list of issue lists, one for each record."""
    identifiers = [(record.get("record_id") or "").strip() for record in records]
    identifier_counts = Counter(identifier for identifier in identifiers if identifier)

    min_length = guidelines.get("min_text_length", 1)
    max_length = guidelines.get("max_text_length", 10000)
    require_unique_ids = guidelines.get("require_unique_record_ids", True)
    issues_by_record: list[list[dict[str, str]]] = []

    for index, record in enumerate(records):
        issues: list[dict[str, str]] = []
        record_id = identifiers[index]
        text = (record.get("text") or "").strip()
        manual_label = (record.get("label") or "").strip()

        if not record_id:
            issues.append({"code": "missing_record_id", "severity": "error", "message": "Record ID is missing."})
        elif require_unique_ids and identifier_counts[record_id] > 1:
            issues.append({"code": "duplicate_record_id", "severity": "error", "message": f"Record ID '{record_id}' appears more than once."})

        if not text:
            issues.append({"code": "missing_text", "severity": "error", "message": "Text is missing or blank."})
        else:
            if len(text) < min_length:
                issues.append({"code": "text_too_short", "severity": "error", "message": f"Text has {len(text)} characters; minimum is {min_length}."})
            if len(text) > max_length:
                issues.append({"code": "text_too_long", "severity": "error", "message": f"Text has {len(text)} characters; maximum is {max_length}."})

        if manual_label and manual_label not in valid_labels:
            issues.append({"code": "invalid_manual_label", "severity": "error", "message": f"Manual label '{manual_label}' is not in the approved label list."})

        issues_by_record.append(issues)

    return issues_by_record
