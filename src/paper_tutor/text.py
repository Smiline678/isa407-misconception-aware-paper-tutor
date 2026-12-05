"""Text normalisation helpers shared by retrieval and evaluation."""

from __future__ import annotations

import re


def normalise_text(text: str) -> str:
    text = text.replace("\ufffe", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()
