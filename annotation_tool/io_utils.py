"""CSV and report file input/output helpers."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from annotation_tool.config import ConfigurationError


INPUT_COLUMNS = ("record_id", "text", "label")
OUTPUT_COLUMNS = (
    "record_id",
    "text",
    "manual_label",
    "suggested_label",
    "final_label",
    "status",
    "annotation_method",
    "issues",
    "suggestion_reason",
)


def read_records(path: str | Path, required_columns: list[str]) -> list[dict[str, str]]:
    """Read records from a UTF-8 CSV file and validate its header."""
    csv_path = Path(path)
    try:
        with csv_path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames is None:
                raise ConfigurationError(f"Input CSV is empty or has no header: {csv_path}")
            missing_columns = [column for column in required_columns if column not in reader.fieldnames]
            if missing_columns:
                missing = ", ".join(missing_columns)
                raise ConfigurationError(f"Input CSV is missing required column(s): {missing}")
            return [
                {key: (value if value is not None else "") for key, value in row.items() if key is not None}
                for row in reader
            ]
    except FileNotFoundError as exc:
        raise ConfigurationError(f"Input CSV file not found: {csv_path}") from exc


def write_annotated_csv(path: str | Path, rows: list[dict[str, Any]]) -> None:
    """Write annotated records to CSV."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=OUTPUT_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in OUTPUT_COLUMNS})


def write_json(path: str | Path, data: dict[str, Any]) -> None:
    """Write a JSON report."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)
        file.write("\n")


def write_text(path: str | Path, content: str) -> None:
    """Write a UTF-8 text report."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content, encoding="utf-8")
