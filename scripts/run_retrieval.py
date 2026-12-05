"""Run TF-IDF retrieval on a benchmark split and report evidence recall."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from paper_tutor.retrieval import TfidfRetriever, load_chunks  # noqa: E402
from paper_tutor.text import normalise_text  # noqa: E402


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test", "all"], default="dev")
    parser.add_argument("--top-k", type=int, default=5)
    args = parser.parse_args()

    benchmark = load_jsonl(ROOT / "data" / "benchmark" / "benchmark.jsonl")
    if args.split != "all":
        benchmark = [item for item in benchmark if item["split"] == args.split]

    retriever = TfidfRetriever(load_chunks(ROOT / "data" / "processed" / "chunks"))

    run_records = []
    evaluated = []
    for item in benchmark:
        retrieved = retriever.retrieve(
            paper_id=item["paper_id"],
            query=item["question"],
            top_k=args.top_k,
        )
        run_records.append({**item, "retrieved": retrieved})

        gold_evidence = item["gold_evidence"]
        if not gold_evidence:
            continue

        retrieved_text = normalise_text(" ".join(chunk["text"] for chunk in retrieved))
        retrieved_pages = {
            page
            for chunk in retrieved
            for page in range(chunk["page_start"], chunk["page_end"] + 1)
        }
        quote_hits = [
            normalise_text(evidence["quote"]) in retrieved_text
            for evidence in gold_evidence
        ]
        page_hits = [
            evidence["page"] in retrieved_pages
            for evidence in gold_evidence
        ]
        evaluated.append(
            {
                "id": item["id"],
                "quote_recall": sum(quote_hits) / len(quote_hits),
                "any_quote_hit": any(quote_hits),
                "page_recall": sum(page_hits) / len(page_hits),
                "any_page_hit": any(page_hits),
            }
        )

    run_dir = ROOT / "data" / "runs"
    run_dir.mkdir(parents=True, exist_ok=True)
    stem = f"tfidf_{args.split}_top{args.top_k}"
    output_path = run_dir / f"{stem}.jsonl"
    with output_path.open("w", encoding="utf-8") as stream:
        for record in run_records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")

    summary = {
        "system": "tfidf_standard_rag",
        "split": args.split,
        "top_k": args.top_k,
        "questions": len(benchmark),
        "evidence_questions": len(evaluated),
        "mean_quote_recall": (
            sum(row["quote_recall"] for row in evaluated) / len(evaluated)
            if evaluated
            else None
        ),
        "any_quote_hit_rate": (
            sum(row["any_quote_hit"] for row in evaluated) / len(evaluated)
            if evaluated
            else None
        ),
        "mean_page_recall": (
            sum(row["page_recall"] for row in evaluated) / len(evaluated)
            if evaluated
            else None
        ),
        "any_page_hit_rate": (
            sum(row["any_page_hit"] for row in evaluated) / len(evaluated)
            if evaluated
            else None
        ),
        "per_item": evaluated,
    }
    summary_path = run_dir / f"{stem}_summary.json"
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({key: value for key, value in summary.items() if key != "per_item"}, indent=2))
    print(f"Saved retrieval run to {output_path}")
    print(f"Saved summary to {summary_path}")


if __name__ == "__main__":
    main()
