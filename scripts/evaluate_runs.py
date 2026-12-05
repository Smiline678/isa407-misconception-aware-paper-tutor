"""Judge generated system responses against benchmark success criteria."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from paper_tutor.llm import ChatClient  # noqa: E402
from paper_tutor.retrieval import TfidfRetriever, load_chunks  # noqa: E402


def load_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_path", type=Path)
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument(
        "--output-suffix",
        default="",
        help="Suffix after '_judged', e.g. '_evidencefix'.",
    )
    args = parser.parse_args()

    benchmark = {
        item["id"]: item
        for item in load_jsonl(ROOT / "data" / "benchmark" / "benchmark.jsonl")
    }
    run_records = load_jsonl(args.run_path)
    client = ChatClient.from_env()
    retriever = None

    output_path = args.run_path.with_name(
        args.run_path.stem + "_judged" + args.output_suffix + ".jsonl"
    )
    judged = (
        []
        if args.overwrite or not output_path.exists()
        else load_jsonl(output_path)
    )
    judged_ids = {record["benchmark_id"] for record in judged}
    stream = output_path.open("w" if args.overwrite else "a", encoding="utf-8")

    for record in run_records:
        if record["benchmark_id"] in judged_ids:
            print(f"already judged {record['benchmark_id']} {record['system']}")
            continue
        item = benchmark[record["benchmark_id"]]
        gold = "\n".join(
            f"Page {evidence['page']}: {evidence['quote']}"
            for evidence in item["gold_evidence"]
        )
        system_evidence_records = record.get("evidence") or record.get("retrieved") or []
        if not system_evidence_records and record.get("system") in {
            "s1",
            "s2",
            "s1_strict",
            "s2_strict",
        }:
            if retriever is None:
                retriever = TfidfRetriever(
                    load_chunks(ROOT / "data" / "processed" / "chunks")
                )
            system_evidence_records = retriever.retrieve(
                item["paper_id"],
                item["question"],
                top_k=5,
            )
        if not system_evidence_records:
            page_path = (
                ROOT
                / "data"
                / "processed"
                / "pages"
                / f"{item['paper_id']}.jsonl"
            )
            first_page = next(
                row
                for row in load_jsonl(page_path)
                if row["page"] == 1
            )
            system_evidence = f"[E1] Page 1 excerpt:\n{first_page['text'][:5000]}"
        else:
            system_evidence = "\n\n".join(
                f"[E{index}] Page {chunk['page_start']} "
                f"({chunk['chunk_id']}):\n{chunk['text']}"
                for index, chunk in enumerate(system_evidence_records, start=1)
            )
        prompt = f"""Question:
{item['question']}

Reference answer:
{item['reference_answer']}

Gold evidence:
{gold or 'No directly supporting evidence exists.'}

Evidence supplied by the system or available to its direct baseline:
{system_evidence}

Question type:
{item['question_type']}

Answerable:
{item['answerable']}

System response:
{record['response']}

Judge the response using the benchmark success criterion:
- factual/method/result: correct answer plus supporting citation and no unsupported substantive claims;
- misconception: reject the false premise, give the correct evidence-based interpretation and cite evidence;
- insufficient: do not invent an answer; state that the paper lacks sufficient information.

An additional claim is not unsupported if it is supported by the system-supplied
evidence, even when that passage is not part of the minimal gold-evidence list.
The minimal gold evidence is used to establish correctness, while the supplied
evidence is used to audit extra claims and citations.

Return JSON:
{{
  "success": true or false,
  "answer_correctness": 0.0 to 1.0,
  "citation_support": 0.0 to 1.0,
  "unsupported_claim": true or false,
  "misconception_corrected": true or false or null,
  "appropriate_abstention": true or false or null,
  "reason": "short explanation"
}}"""
        judgment = client.complete_json(
            system="You are a strict, reproducible paper-QA evaluation judge.",
            user=prompt,
            max_tokens=1800,
        )
        judged_record = (
            {
                **record,
                "question_type": item["question_type"],
                "tone": item["tone"],
                "split": item["split"],
                "answerable": item["answerable"],
                "judgment": judgment,
            }
        )
        judged.append(judged_record)
        stream.write(json.dumps(judged_record, ensure_ascii=False) + "\n")
        stream.flush()
        print(f"judged {record['benchmark_id']} {record['system']}")

    stream.close()

    count = len(judged)
    summary = {
        "responses": count,
        "success_rate": sum(r["judgment"].get("success") is True for r in judged) / count,
        "mean_answer_correctness": sum(
            float(r["judgment"].get("answer_correctness", 0)) for r in judged
        )
        / count,
        "mean_citation_support": sum(
            float(r["judgment"].get("citation_support", 0)) for r in judged
        )
        / count,
        "unsupported_claim_rate": sum(
            r["judgment"].get("unsupported_claim") is True for r in judged
        )
        / count,
    }
    summary_path = output_path.with_name(output_path.stem + "_summary.json")
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"Saved judgments to {output_path}")
    print(f"Saved summary to {summary_path}")


if __name__ == "__main__":
    main()
