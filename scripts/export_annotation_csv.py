"""Export the S3 manual-review sample as a two-reviewer CSV."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUN_PATH = ROOT / "data" / "system_runs" / "s3_test_deepseek-flash_top5_judged.jsonl"
BENCHMARK_PATH = ROOT / "data" / "benchmark" / "benchmark.jsonl"
OUTPUT_PATH = ROOT / "data" / "manual_review" / "s3_annotation.csv"


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> None:
    benchmark = {item["id"]: item for item in load_jsonl(BENCHMARK_PATH)}
    judged = load_jsonl(RUN_PATH)

    grouped = defaultdict(list)
    for record in judged:
        item = benchmark[record["benchmark_id"]]
        grouped[(item["question_type"], item["tone"])].append(record)

    selected = []
    selected_ids = set()
    for key in sorted(grouped):
        record = grouped[key][0]
        selected.append(record)
        selected_ids.add(record["benchmark_id"])
    for record in judged:
        if len(selected) >= 12:
            break
        if record["benchmark_id"] not in selected_ids:
            selected.append(record)
            selected_ids.add(record["benchmark_id"])

    fields = [
        "case_id",
        "benchmark_id",
        "paper_id",
        "question_type",
        "tone",
        "question",
        "reference_answer",
        "gold_evidence",
        "system_response",
        "reviewer1_success",
        "reviewer1_citation",
        "reviewer1_unsupported_claim",
        "reviewer1_notes",
        "reviewer2_success",
        "reviewer2_citation",
        "reviewer2_unsupported_claim",
        "reviewer2_notes",
    ]

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_PATH.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for index, record in enumerate(selected, start=1):
            item = benchmark[record["benchmark_id"]]
            gold = "\n".join(
                f"Page {evidence['page']}: {evidence['quote']}"
                for evidence in item["gold_evidence"]
            )
            writer.writerow(
                {
                    "case_id": f"case_{index:02d}",
                    "benchmark_id": item["id"],
                    "paper_id": item["paper_id"],
                    "question_type": item["question_type"],
                    "tone": item["tone"],
                    "question": item["question"],
                    "reference_answer": item["reference_answer"],
                    "gold_evidence": gold,
                    "system_response": record["response"],
                    "reviewer1_success": "",
                    "reviewer1_citation": "",
                    "reviewer1_unsupported_claim": "",
                    "reviewer1_notes": "",
                    "reviewer2_success": "",
                    "reviewer2_citation": "",
                    "reviewer2_unsupported_claim": "",
                    "reviewer2_notes": "",
                }
            )

    print(f"Exported {len(selected)} cases to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
