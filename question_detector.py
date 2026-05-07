"""
question_detector.py
Finds the most relevant question inside a block of OCR text.
Strategy (in priority order):
  1. Lines that end with '?'
  2. Lines that start with a common question word (What, How, Why, …)
  3. Fall back to the last non-empty sentence if nothing else found.
"""

import re

# Common question-starter words / phrases
QUESTION_STARTERS = (
    r"\bwhat\b", r"\bwho\b", r"\bwhen\b", r"\bwhere\b",
    r"\bwhy\b",  r"\bhow\b", r"\bwhich\b", r"\bwhose\b",
    r"\bwhom\b", r"\bcan\b", r"\bcould\b", r"\bwould\b",
    r"\bshould\b", r"\bis\b", r"\bare\b", r"\bdo\b", r"\bdoes\b",
    r"\bdid\b", r"\bwill\b",
)

_STARTER_PATTERN = re.compile(
    "|".join(QUESTION_STARTERS), flags=re.IGNORECASE
)


def _score_line(line: str) -> int:
    """Return a priority score for how likely a line is a question (higher = better)."""
    score = 0
    stripped = line.strip()
    if not stripped:
        return -1
    if stripped.endswith("?"):
        score += 10
    if _STARTER_PATTERN.match(stripped):
        score += 5
    # Prefer longer, more complete sentences
    score += min(len(stripped) // 20, 3)
    return score


def find_question(text: str) -> str | None:
    """
    Return the best question candidate from the OCR text.
    Returns None if no question-like text is found.
    """
    if not text:
        return None

    lines = [l.strip() for l in text.splitlines() if l.strip()]

    best_line = None
    best_score = 0

    for line in lines:
        score = _score_line(line)
        if score > best_score:
            best_score = score
            best_line = line

    # Require at least a score of 1 (non-empty line) to return something
    if best_score > 0 and best_line:
        return best_line

    return None
