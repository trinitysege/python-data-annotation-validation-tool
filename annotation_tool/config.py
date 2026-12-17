"""Configuration loading and validation helpers."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigurationError(ValueError):
    """Raised when a labels or guidelines configuration is invalid."""


def load_json(path: str | Path) -> dict[str, Any]:
    """Load a JSON object from *path* and provide useful error messages."""
    config_path = Path(path)
    try:
        with config_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError as exc:
        raise ConfigurationError(f"Configuration file not found: {config_path}") from exc
    except json.JSONDecodeError as exc:
        raise ConfigurationError(
            f"Invalid JSON in {config_path} at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc

    if not isinstance(data, dict):
        raise ConfigurationError(f"The top level of {config_path} must be a JSON object.")
    return data


def load_labels(path: str | Path) -> dict[str, Any]:
    """Load and validate the label definitions."""
    data = load_json(path)
    labels = data.get("labels")
    default_label = data.get("default_label")

    if not isinstance(labels, list) or not labels:
        raise ConfigurationError("labels.json must contain a non-empty 'labels' list.")

    names: list[str] = []
    for index, item in enumerate(labels):
        if not isinstance(item, dict):
            raise ConfigurationError(f"Label at index {index} must be an object.")
        name = item.get("name")
        keywords = item.get("keywords", [])
        if not isinstance(name, str) or not name.strip():
            raise ConfigurationError(f"Label at index {index} must have a non-empty name.")
        if name.strip() in names:
            raise ConfigurationError(f"Duplicate label name: {name.strip()}")
        if not isinstance(keywords, list) or not all(
            isinstance(keyword, str) and keyword.strip() for keyword in keywords
        ):
            raise ConfigurationError(f"Keywords for label '{name}' must be non-empty strings.")
        names.append(name.strip())

    if not isinstance(default_label, str) or default_label not in names:
        raise ConfigurationError("default_label must match one of the configured label names.")

    return data


def load_guidelines(path: str | Path) -> dict[str, Any]:
    """Load and validate annotation guidelines."""
    data = load_json(path)
    required_columns = data.get("required_columns")
    if not isinstance(required_columns, list) or not required_columns:
        raise ConfigurationError("guidelines.json must contain a non-empty 'required_columns' list.")
    if not all(isinstance(column, str) and column.strip() for column in required_columns):
        raise ConfigurationError("Every required column name must be a non-empty string.")

    min_length = data.get("min_text_length", 1)
    max_length = data.get("max_text_length", 10000)
    if not isinstance(min_length, int) or min_length < 0:
        raise ConfigurationError("min_text_length must be a non-negative integer.")
    if not isinstance(max_length, int) or max_length < min_length:
        raise ConfigurationError("max_text_length must be an integer greater than or equal to min_text_length.")
    return data
