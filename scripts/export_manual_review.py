"""Export a deterministic stratified S3 sample for human validation."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUN_PATH = ROOT / "data" / "system_runs" / "s3_test_deepseek-flash_top5_judged.jsonl"
BENCHMARK_PATH = ROOT / "data" / "benchmark" / "benchmark.jsonl"
OUTPUT_PATH = ROOT / "data" / "manual_review" / "s3_test_sample.md"


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> None:
    benchmark = {item["id"]: item for item in load_jsonl(BENCHMARK_PATH)}
    judged = load_jsonl(RUN_PATH)

    selected = []
    selected_ids = set()
    grouped = defaultdict(list)
    for record in judged:
        item = benchmark[record["benchmark_id"]]
        grouped[(item["question_type"], item["tone"])].append(record)

    # One per type/tone stratum, then fill to 12 with remaining cases.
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

    lines = [
        "# Manual validation sample",
        "",
        "Review each response without changing the automatically generated files.",
        "Mark success, citation support, and unsupported claims independently.",
        "",
    ]
    for index, record in enumerate(selected, start=1):
        item = benchmark[record["benchmark_id"]]
        gold = "\n".join(
            f"- Page {evidence['page']}: {evidence['quote']}"
            for evidence in item["gold_evidence"]
        )
        lines.extend(
            [
                f"## Case {index}: {item['id']}",
                "",
                f"**Type:** {item['question_type']}  ",
                f"**Tone:** {item['tone']}  ",
                f"**Question:** {item['question']}",
                "",
                f"**Reference answer:** {item['reference_answer']}",
                "",
                "**Gold evidence:**",
                "",
                gold or "- No directly supporting evidence exists.",
                "",
                "**System response:**",
                "",
                record["response"],
                "",
                f"**Automatic judge:** success={record['judgment'].get('success')}",
                "",
                f"**Judge reason:** {record['judgment'].get('reason', '')}",
                "",
                "**Human success verdict:** [ ] Yes  [ ] No",
                "",
                "**Human citation support:** [ ] Supported  [ ] Partially supported  [ ] Unsupported",
                "",
                "**Unsupported substantive claim found:** [ ] Yes  [ ] No",
                "",
                "**Reviewer notes:**",
                "",
                "---",
                "",
            ]
        )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Exported {len(selected)} cases to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
