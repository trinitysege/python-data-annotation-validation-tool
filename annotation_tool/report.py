"""Summary report generation."""

from __future__ import annotations

from collections import Counter
from typing import Any


def build_summary(rows: list[dict[str, Any]], configured_labels: list[str]) -> dict[str, Any]:
    """Build machine-readable project metrics from annotated rows."""
    status_counts = Counter(row["status"] for row in rows)
    label_counts = Counter(row["final_label"] for row in rows if row["final_label"])
    issue_counts: Counter[str] = Counter()
    for row in rows:
        for issue in row["issue_details"]:
            issue_counts[issue["code"]] += 1

    return {
        "total_records": len(rows),
        "status_counts": {
            "validated_manual": status_counts.get("validated_manual", 0),
            "needs_review": status_counts.get("needs_review", 0),
            "invalid": status_counts.get("invalid", 0),
        },
        "label_counts": {label: label_counts.get(label, 0) for label in configured_labels},
        "issue_counts": dict(sorted(issue_counts.items())),
        "manual_labels_present": sum(1 for row in rows if row["manual_label"]),
        "rule_based_suggestions": sum(1 for row in rows if row["annotation_method"] == "keyword_rule_suggestion"),
        "human_review_required": sum(1 for row in rows if row["status"] == "needs_review"),
        "invalid_records": status_counts.get("invalid", 0),
        "note": "Keyword suggestions are not verified annotations. Review and approve them against the annotation guidelines before using them as ground truth.",
    }


def render_markdown_summary(summary: dict[str, Any]) -> str:
    """Render summary metrics as a Markdown report."""
    lines = [
        "# Annotation Summary Report",
        "",
        f"**Total records:** {summary['total_records']}",
        "",
        "## Record status",
        "",
        "| Status | Records |",
        "|---|---:|",
    ]
    for status, count in summary["status_counts"].items():
        lines.append(f"| {status.replace('_', ' ').title()} | {count} |")

    lines.extend(["", "## Final label distribution", "", "| Label | Records |", "|---|---:|"])
    for label, count in summary["label_counts"].items():
        lines.append(f"| {label} | {count} |")

    lines.extend(["", "## Validation issues", "", "| Issue | Occurrences |", "|---|---:|"])
    if summary["issue_counts"]:
        for issue, count in summary["issue_counts"].items():
            lines.append(f"| {issue} | {count} |")
    else:
        lines.append("| None | 0 |")

    lines.extend([
        "",
        "## Review note",
        "",
        summary["note"],
        "",
        "Rows marked `needs_review` or `invalid` should not be treated as approved labels.",
        "",
    ])
    return "\n".join(lines)
