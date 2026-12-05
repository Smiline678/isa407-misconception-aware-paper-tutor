"""Run one or more paper-tutor systems on a benchmark split."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from paper_tutor.llm import ChatClient  # noqa: E402
from paper_tutor.retrieval import TfidfRetriever, load_chunks  # noqa: E402
from paper_tutor.systems import (  # noqa: E402
    direct_answer,
    misconception_agent,
    ragging_answer,
)


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--split", choices=["dev", "test", "all"], default="dev")
    parser.add_argument(
        "--systems",
        default="s0,s1,s2,s3",
        help=(
            "Comma-separated subset of "
            "s0,s1,s2,s3,s1_strict,s2_strict"
        ),
    )
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    systems = [item.strip().lower() for item in args.systems.split(",") if item.strip()]
    unknown = set(systems) - {"s0", "s1", "s2", "s3", "s1_strict", "s2_strict"}
    if unknown:
        raise ValueError(f"Unknown systems: {unknown}")

    benchmark = load_jsonl(ROOT / "data" / "benchmark" / "benchmark.jsonl")
    if args.split != "all":
        benchmark = [item for item in benchmark if item["split"] == args.split]
    if args.limit:
        benchmark = benchmark[: args.limit]

    metadata = {
        item["paper_id"]: item
        for item in json.loads(
            (ROOT / "data" / "papers" / "metadata.json").read_text(encoding="utf-8")
        )
    }
    page_records = {}
    for paper_id in metadata:
        page_records[paper_id] = load_jsonl(
            ROOT / "data" / "processed" / "pages" / f"{paper_id}.jsonl"
        )

    retriever = TfidfRetriever(load_chunks(ROOT / "data" / "processed" / "chunks"))
    client = ChatClient.from_env()

    output_dir = ROOT / "data" / "system_runs"
    output_dir.mkdir(parents=True, exist_ok=True)
    safe_model = client.model.replace("/", "_")

    for system in systems:
        output_path = output_dir / f"{system}_{args.split}_{safe_model}_top{args.top_k}.jsonl"
        records = (
            []
            if args.overwrite or not output_path.exists()
            else load_jsonl(output_path)
        )
        existing_ids = {record["benchmark_id"] for record in records}
        stream = output_path.open("w" if args.overwrite else "a", encoding="utf-8")

        for item in benchmark:
            if item["id"] in existing_ids:
                print(f"{system} {item['id']} already complete")
                continue
            paper_id = item["paper_id"]
            paper = metadata[paper_id]
            first_page = next(row["text"] for row in page_records[paper_id] if row["page"] == 1)
            retrieved = retriever.retrieve(paper_id, item["question"], top_k=args.top_k)

            if system == "s0":
                result = direct_answer(
                    client,
                    question=item["question"],
                    paper_title=paper["title"],
                    first_page_text=first_page,
                )
            elif system in {"s1", "s2", "s1_strict", "s2_strict"}:
                result = ragging_answer(
                    client,
                    question=item["question"],
                    paper_title=paper["title"],
                    retrieved=retrieved,
                    beginner=system in {"s2", "s2_strict"},
                    strict=system.endswith("_strict"),
                )
            else:
                result = misconception_agent(
                    client,
                    retriever,
                    paper_id=paper_id,
                    question=item["question"],
                    paper_title=paper["title"],
                    initial_retrieved=retrieved,
                )

            records.append(
                {
                    "benchmark_id": item["id"],
                    "paper_id": paper_id,
                    "system": system,
                    "model": client.model,
                    "question": item["question"],
                    **result,
                }
            )
            stream.write(json.dumps(records[-1], ensure_ascii=False) + "\n")
            stream.flush()
            print(f"{system} {item['id']} complete")

        stream.close()
        print(f"Completed {len(records)} responses in {output_path}")


if __name__ == "__main__":
    main()
