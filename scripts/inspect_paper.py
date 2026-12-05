"""Print page excerpts containing selected analytical keywords."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TERMS = [
    "we propose",
    "we introduce",
    "limitation",
    "outperform",
    "result",
    "future work",
    "dataset",
    "evidence",
]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paper_id")
    parser.add_argument("--terms", nargs="*", default=DEFAULT_TERMS)
    parser.add_argument("--max-chars", type=int, default=5000)
    args = parser.parse_args()

    page_path = ROOT / "data" / "processed" / "pages" / f"{args.paper_id}.jsonl"
    records = [
        json.loads(line)
        for line in page_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    for record in records:
        text = record["text"]
        lower = text.lower()
        if any(term.lower() in lower for term in args.terms):
            print(f"\n--- PAGE {record['page']} ---\n")
            print(text[: args.max_chars])


if __name__ == "__main__":
    main()
