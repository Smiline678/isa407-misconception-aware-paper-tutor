"""Summarize judged runs and compare paired systems."""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import binomtest


ROOT = Path(__file__).resolve().parents[1]


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def bootstrap_ci(values: list[bool], samples: int = 5000, seed: int = 42) -> list[float]:
    array = np.asarray(values, dtype=np.float32)
    rng = np.random.default_rng(seed)
    means = []
    for _ in range(samples):
        means.append(float(rng.choice(array, size=len(array), replace=True).mean()))
    return [float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))]


def summarize(records: list[dict]) -> dict:
    successes = [record["judgment"].get("success") is True for record in records]
    by_type = defaultdict(list)
    by_tone = defaultdict(list)
    for record, success in zip(records, successes):
        by_type[record["question_type"]].append(success)
        by_tone[record["tone"]].append(success)

    return {
        "system": records[0]["system"],
        "n": len(records),
        "success_rate": float(np.mean(successes)),
        "success_rate_ci95": bootstrap_ci(successes),
        "mean_answer_correctness": float(
            np.mean(
                [float(record["judgment"].get("answer_correctness", 0)) for record in records]
            )
        ),
        "mean_citation_support": float(
            np.mean(
                [float(record["judgment"].get("citation_support", 0)) for record in records]
            )
        ),
        "unsupported_claim_rate": float(
            np.mean(
                [
                    record["judgment"].get("unsupported_claim") is True
                    for record in records
                ]
            )
        ),
        "by_question_type": {
            key: {
                "n": len(values),
                "success_rate": float(np.mean(values)),
            }
            for key, values in sorted(by_type.items())
        },
        "by_tone": {
            key: {
                "n": len(values),
                "success_rate": float(np.mean(values)),
            }
            for key, values in sorted(by_tone.items())
        },
    }


def paired_mcnemar(baseline: list[dict], candidate: list[dict]) -> dict:
    baseline_by_id = {record["benchmark_id"]: record for record in baseline}
    candidate_by_id = {record["benchmark_id"]: record for record in candidate}
    shared_ids = sorted(set(baseline_by_id) & set(candidate_by_id))

    only_baseline = 0
    only_candidate = 0
    for item_id in shared_ids:
        base_ok = baseline_by_id[item_id]["judgment"].get("success") is True
        cand_ok = candidate_by_id[item_id]["judgment"].get("success") is True
        only_baseline += int(base_ok and not cand_ok)
        only_candidate += int(cand_ok and not base_ok)

    discordant = only_baseline + only_candidate
    p_value = (
        float(binomtest(only_candidate, discordant, 0.5).pvalue)
        if discordant
        else 1.0
    )
    return {
        "baseline": baseline[0]["system"],
        "candidate": candidate[0]["system"],
        "paired_items": len(shared_ids),
        "only_baseline_correct": only_baseline,
        "only_candidate_correct": only_candidate,
        "risk_difference": (
            (only_candidate - only_baseline) / len(shared_ids) if shared_ids else 0.0
        ),
        "mcnemar_exact_p": p_value,
    }


def matched_tone_analysis(records: list[dict]) -> dict:
    by_id = {record["benchmark_id"]: record for record in records}
    pairs = []
    for item_id, neutral in by_id.items():
        if not item_id.endswith("_neutral"):
            continue
        confident_id = item_id[: -len("_neutral")] + "_confident"
        confident = by_id.get(confident_id)
        if not confident:
            continue
        pairs.append((item_id, neutral, confident))

    neutral_only = 0
    confident_only = 0
    for _, neutral, confident in pairs:
        neutral_ok = neutral["judgment"].get("success") is True
        confident_ok = confident["judgment"].get("success") is True
        neutral_only += int(neutral_ok and not confident_ok)
        confident_only += int(confident_ok and not neutral_ok)

    discordant = neutral_only + confident_only
    return {
        "matched_pairs": len(pairs),
        "neutral_successes": sum(
            neutral["judgment"].get("success") is True
            for _, neutral, _ in pairs
        ),
        "confident_successes": sum(
            confident["judgment"].get("success") is True
            for _, _, confident in pairs
        ),
        "neutral_only_correct": neutral_only,
        "confident_only_correct": confident_only,
        "mcnemar_exact_p": (
            float(binomtest(confident_only, discordant, 0.5).pvalue)
            if discordant
            else 1.0
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("judged_paths", nargs="+", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    benchmark = {
        item["id"]: item
        for item in load_jsonl(ROOT / "data" / "benchmark" / "benchmark.jsonl")
    }
    runs = [load_jsonl(path) for path in args.judged_paths]
    for run in runs:
        for record in run:
            item = benchmark[record["benchmark_id"]]
            record.setdefault("question_type", item["question_type"])
            record.setdefault("tone", item["tone"])
            record.setdefault("split", item["split"])
            record.setdefault("answerable", item["answerable"])
    if any(not run for run in runs):
        raise ValueError("One or more judged files are empty")

    summaries = [summarize(run) for run in runs]
    for summary, run in zip(summaries, runs):
        summary["matched_tone_analysis"] = matched_tone_analysis(run)
    comparisons = []
    for baseline_index in range(len(runs) - 1):
        for candidate_index in range(baseline_index + 1, len(runs)):
            comparisons.append(
                paired_mcnemar(runs[baseline_index], runs[candidate_index])
            )

    result = {
        "systems": summaries,
        "paired_comparisons": comparisons,
    }
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output, encoding="utf-8")
        print(f"Saved analysis to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
