"""Transparent keyword-based label suggestions."""

from __future__ import annotations

import re
from typing import Any


def _keyword_matches(text: str, keyword: str) -> bool:
    """Match a keyword or phrase as a whole term, ignoring letter case."""
    pattern = rf"(?<!\w){re.escape(keyword.strip())}(?!\w)"
    return re.search(pattern, text, flags=re.IGNORECASE) is not None


def suggest_label(text: str, label_config: dict[str, Any]) -> tuple[str, str]:
    """Suggest a label using configured keyword matches.

    The suggestion is rule-based, not an AI prediction. If several labels match,
    the label with the most matching keywords wins. Configuration order breaks
    ties, making the result deterministic.
    """
    cleaned_text = (text or "").strip()
    default_label = label_config["default_label"]
    if not cleaned_text:
        return default_label, "No text supplied; default label used. Human review required."

    best_label = default_label
    best_matches: list[str] = []

    for label in label_config["labels"]:
        name = label["name"].strip()
        if name == default_label:
            continue
        matches = [
            keyword.strip()
            for keyword in label.get("keywords", [])
            if _keyword_matches(cleaned_text, keyword)
        ]
        if len(matches) > len(best_matches):
            best_label = name
            best_matches = matches

    if best_matches:
        reason = "Matched keyword(s): " + ", ".join(best_matches)
    else:
        reason = f"No configured keywords matched; defaulted to '{default_label}'. Human review required."
    return best_label, reason
