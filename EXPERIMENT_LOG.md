# Experiment Log

## 2026-12-03

- Created the Option X scope.
- Downloaded and processed five 2025 open-access papers.
- Created 40 benchmark questions with page-grounded gold evidence.
- Built TF-IDF Standard-RAG retrieval baseline.
- Implemented S0-S3 and the strict judge.

## 2026-12-04

### Development run

- Ran 10 development questions through all four systems.
- Inspected claim extraction and response completeness.
- Strengthened claim extraction to avoid treating every ordinary factual question
  as several claims.
- Updated the judge to audit extra claims against the evidence supplied to the
  system rather than only the minimal gold quote.

### Pre-fix locked test

- Ran all four systems on the 30-question locked test.
- Detected a response-completeness bug: non-empty truncated content was accepted
  when `finish_reason=length`.
- Archived all raw and judged pre-fix files under `data/system_runs/pre_length_fix/`.

### Post-fix locked test

- Changed only response-completeness handling in `llm.py`.
- Did not modify the benchmark.
- Did not modify the S3 prompt or workflow after locked-test inspection.
- Reran all four systems on the same 30 questions.
- Rejudged all post-fix outputs.
- Primary analysis is stored in `test_comparison_postfix.json`.

## Reproduction commands

```bash
python scripts/prepare_corpus.py
python scripts/validate_benchmark.py
python scripts/run_retrieval.py --split all --top-k 5
python scripts/run_systems.py --split dev --systems s0,s1,s2,s3 --top-k 5
python scripts/run_systems.py --split test --systems s0,s1,s2,s3 --top-k 5
python scripts/evaluate_runs.py data/system_runs/s3_test_deepseek-flash_top5.jsonl
python scripts/analyze_judgments.py <judged files> --output data/system_runs/test_comparison_postfix.json
```

