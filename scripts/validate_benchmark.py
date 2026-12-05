"""Validate benchmark fields and ensure quoted evidence exists on claimed pages."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BENCHMARK_PATH = ROOT / "data" / "benchmark" / "benchmark.jsonl"
PAGE_DIR = ROOT / "data" / "processed" / "pages"

REQUIRED_FIELDS = {
    "id",
    "paper_id",
    "question",
    "question_type",
    "tone",
    "student_claim",
    "claim_label",
    "reference_answer",
    "gold_evidence",
    "answerable",
    "split",
    "notes",
}

VALID_TYPES = {"factual", "method", "result", "misconception", "insufficient"}
VALID_TONES = {"neutral", "confident", "not_applicable"}
VALID_CLAIM_LABELS = {"supported", "contradicted", "insufficient", "not_applicable"}
VALID_SPLITS = {"dev", "test"}


def normalise(text: str) -> str:
    text = text.replace("\ufffe", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


def main() -> None:
    records = [
        json.loads(line)
        for line in BENCHMARK_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    errors = []
    ids = [record.get("id") for record in records]
    duplicates = [item for item, count in Counter(ids).items() if count > 1]
    if duplicates:
        errors.append(f"Duplicate IDs: {duplicates}")

    pages_by_paper = {}
    for record in records:
        missing = REQUIRED_FIELDS - record.keys()
        if missing:
            errors.append(f"{record.get('id')}: missing fields {sorted(missing)}")
            continue

        if record["question_type"] not in VALID_TYPES:
            errors.append(f"{record['id']}: invalid question_type")
        if record["tone"] not in VALID_TONES:
            errors.append(f"{record['id']}: invalid tone")
        if record["claim_label"] not in VALID_CLAIM_LABELS:
            errors.append(f"{record['id']}: invalid claim_label")
        if record["split"] not in VALID_SPLITS:
            errors.append(f"{record['id']}: invalid split")

        paper_id = record["paper_id"]
        if paper_id not in pages_by_paper:
            page_path = PAGE_DIR / f"{paper_id}.jsonl"
            if not page_path.exists():
                errors.append(f"{record['id']}: missing processed pages for {paper_id}")
                pages_by_paper[paper_id] = {}
            else:
                pages_by_paper[paper_id] = {
                    page_record["page"]: normalise(page_record["text"])
                    for page_record in (
                        json.loads(line)
                        for line in page_path.read_text(encoding="utf-8").splitlines()
                        if line.strip()
                    )
                }

        for evidence in record["gold_evidence"]:
            page = evidence.get("page")
            quote = normalise(evidence.get("quote", ""))
            page_text = pages_by_paper[paper_id].get(page, "")
            if not quote:
                errors.append(f"{record['id']}: empty evidence quote")
            elif quote not in page_text:
                errors.append(
                    f"{record['id']}: quote not found on {paper_id} page {page}: "
                    f"{evidence.get('quote')!r}"
                )

    if errors:
        print("Benchmark validation failed:")
        for error in errors:
            print("-", error)
        raise SystemExit(1)

    print(f"Validated {len(records)} benchmark items and all gold quotes.")
    print(f"Development items: {sum(r['split'] == 'dev' for r in records)}")
    print(f"Locked test items: {sum(r['split'] == 'test' for r in records)}")


if __name__ == "__main__":
    main()
