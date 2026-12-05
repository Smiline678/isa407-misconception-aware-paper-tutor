"""Download the benchmark papers from their recorded arXiv PDF URLs."""

from __future__ import annotations

import json
from pathlib import Path

import requests


ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "data" / "papers"
PDF_DIR = PAPER_DIR / "pdf"


def main() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    metadata = json.loads((PAPER_DIR / "metadata.json").read_text(encoding="utf-8"))

    for paper in metadata:
        output_path = PAPER_DIR / paper["file"]
        output_path.parent.mkdir(parents=True, exist_ok=True)
        if output_path.exists() and output_path.stat().st_size > 0:
            print(f"skip existing {output_path}")
            continue

        response = requests.get(paper["pdf_url"], timeout=120)
        response.raise_for_status()
        output_path.write_bytes(response.content)
        print(f"downloaded {paper['paper_id']} -> {output_path}")


if __name__ == "__main__":
    main()
