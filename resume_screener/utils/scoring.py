"""Utilities for extracting and validating suitability scores."""
import re

_SCORE_PATTERN = re.compile(
    r"Suitability\s+Score\s*[:\-]?\s*(\d{1,3})\s*%",
    flags=re.IGNORECASE,
)


def extract_suitability_score(text: str) -> int | None:
    """Return the last valid 0-100 suitability score, if present."""
    matches = _SCORE_PATTERN.findall(text)
    if not matches:
        return None

    score = int(matches[-1])
    return score if 0 <= score <= 100 else None
