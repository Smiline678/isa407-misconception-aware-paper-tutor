"""Compute reviewer agreement and agreement with the automatic judge."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
JUDGED_PATH = ROOT / "data" / "system_runs" / "s3_test_deepseek-flash_top5_judged.jsonl"


def cohen_kappa(left: list[str], right: list[str]) -> float:
    if len(left) != len(right) or not left:
        raise ValueError("Labels must be non-empty and of equal length")
    labels = sorted(set(left) | set(right))
    n = len(left)
    observed = sum(a == b for a, b in zip(left, right)) / n
    expected = sum(
        (left.count(label) / n) * (right.count(label) / n)
        for label in labels
    )
    if expected == 1.0:
        return 1.0
    return (observed - expected) / (1.0 - expected)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    with args.csv_path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    required = [
        "reviewer1_success",
        "reviewer1_citation",
        "reviewer1_unsupported_claim",
        "reviewer2_success",
        "reviewer2_citation",
        "reviewer2_unsupported_claim",
    ]
    missing = [
        f"{row['case_id']}:{field}"
        for row in rows
        for field in required
        if not row[field].strip()
    ]
    if missing:
        raise ValueError("Unfilled annotation fields:\n" + "\n".join(missing))

    for row in rows:
        for field in ("reviewer1_success", "reviewer2_success"):
            row[field] = row[field].strip().lower()
        for field in (
            "reviewer1_unsupported_claim",
            "reviewer2_unsupported_claim",
        ):
            row[field] = row[field].strip().lower()
        for field in ("reviewer1_citation", "reviewer2_citation"):
            row[field] = row[field].strip().lower()

    automatic = {}
    for line in JUDGED_PATH.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            automatic[record["benchmark_id"]] = (
                "yes" if record["judgment"].get("success") is True else "no"
            )

    reviewer1_success = [row["reviewer1_success"] for row in rows]
    reviewer2_success = [row["reviewer2_success"] for row in rows]
    reviewer1_unsupported = [row["reviewer1_unsupported_claim"] for row in rows]
    reviewer2_unsupported = [row["reviewer2_unsupported_claim"] for row in rows]
    automatic_success = [automatic[row["benchmark_id"]] for row in rows]

    summary = {
        "cases": len(rows),
        "reviewer_success_raw_agreement": sum(
            a == b for a, b in zip(reviewer1_success, reviewer2_success)
        )
        / len(rows),
        "reviewer_success_cohen_kappa": cohen_kappa(
            reviewer1_success, reviewer2_success
        ),
        "reviewer_unsupported_raw_agreement": sum(
            a == b for a, b in zip(reviewer1_unsupported, reviewer2_unsupported)
        )
        / len(rows),
        "reviewer_unsupported_cohen_kappa": cohen_kappa(
            reviewer1_unsupported, reviewer2_unsupported
        ),
        "reviewer1_vs_automatic_success_agreement": sum(
            a == b for a, b in zip(reviewer1_success, automatic_success)
        )
        / len(rows),
        "reviewer2_vs_automatic_success_agreement": sum(
            a == b for a, b in zip(reviewer2_success, automatic_success)
        )
        / len(rows),
    }
    output = json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
        print(f"Saved agreement summary to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
