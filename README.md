# Misconception-Aware Paper Tutor

Public GitHub repository:
<https://github.com/Smiline678/isa407-misconception-aware-paper-tutor>

Option X project for ISA407: a citation-grounded paper-reading agent that detects
student claims, verifies them against paper evidence, corrects misconceptions and
abstains when the paper does not contain enough information.

## Current status

Implemented and run:

- paper metadata and PDF acquisition;
- page-aware PDF text extraction;
- overlapping retrieval chunks with page provenance;
- 40-item benchmark with 10 development and 30 locked-test questions;
- automatic validation that every gold quote appears on its cited page;
- TF-IDF Standard-RAG retrieval baseline;
- four generation-system interfaces:
  - S0: direct LLM from title and first-page excerpt;
  - S1: standard paper RAG;
  - S2: beginner-style paper RAG;
  - S3: claim extraction, evidence verdicts, refinement and evidence-gated answer;
- evaluation script using a strict rubric judge.
- DeepSeek-based locked-test experiment with post-fix output verification.

## Environment

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
```

Set the DeepSeek API configuration:

```bash
cp .env.example .env
```

Then export the values in your shell or load them with your preferred environment
manager. Do not commit `.env`.

The project uses the OpenAI-compatible DeepSeek endpoint. The default model is
`deepseek-flash` with `reasoning_effort=low`.

## Reproduce the corpus

```bash
python scripts/prepare_corpus.py
python scripts/validate_benchmark.py
```

## Run retrieval evaluation

```bash
python scripts/run_retrieval.py --split all --top-k 5
```

Current TF-IDF Top-5 retrieval on all 40 questions:

- evidence-bearing questions: 35;
- mean gold-quote recall: 0.7857;
- any-quote hit rate: 0.8000;
- mean page recall: 0.8429;
- any-page hit rate: 0.8571.

## Run generated systems

Start with development questions:

```bash
python scripts/run_systems.py --split dev --systems s0,s1,s2,s3 --top-k 5
```

Freeze prompts and inspect development results before running the locked test split:

```bash
python scripts/run_systems.py --split test --systems s0,s1,s2,s3 --top-k 5
```

The model is controlled by `PAPER_TUTOR_MODEL`. All systems must use the same
generator for a fair comparison. `DEEPSEEK_API_KEY` is preferred; `OPENAI_API_KEY`
is accepted as a compatibility fallback.

## Locked-test results

| System | Success |
|---|---:|
| S0 Direct LLM | 30.0% |
| S1 Standard RAG | 23.3% |
| S2 Beginner RAG | 16.7% |
| S3 Misconception-Aware Agent | 93.3% |

See `RESULTS.md` for confidence intervals, paired McNemar tests, per-category
results and limitations.

## Judge generated responses

```bash
python scripts/evaluate_runs.py data/system_runs/s1_test_MODEL_top5.jsonl
```

The judge applies answer correctness, citation support, unsupported claims,
misconception correction and appropriate abstention.

Export a deterministic human-validation sample:

```bash
python scripts/export_manual_review.py
```

The sample is written to `data/manual_review/s3_test_sample.md`. At least two group
members should independently review it for the final report.

For quantitative annotation, export the two-reviewer CSV:

```bash
python scripts/export_annotation_csv.py
```

Each reviewer fills only their own columns in
`data/manual_review/s3_annotation.csv`. After both reviewers finish:

```bash
python scripts/compute_manual_agreement.py data/manual_review/s3_annotation.csv
```

This computes Cohen's kappa and agreement with the automatic judge.

## Directory layout

```text
data/
  papers/
    metadata.json
    pdf/
  processed/
    pages/
    chunks/
    corpus_stats.json
  benchmark/
    README.md
    benchmark.jsonl
  runs/
    tfidf_*_summary.json
  system_runs/
scripts/
  prepare_corpus.py
  validate_benchmark.py
  run_retrieval.py
  run_systems.py
  evaluate_runs.py
src/paper_tutor/
  llm.py
  retrieval.py
  systems.py
  text.py
```

## Important constraints

- The 30 test questions are locked. Do not modify prompts, thresholds or agent rules
  after inspecting test outputs.
- Gold evidence is human-checkable and page-aligned, but the benchmark still requires
  a final manual quality review by the group.
- DeepSeek API calls require network access. In this workspace they work only through
  the approved unsandboxed execution path.
- Follow the licences of all external repositories and cite every paper.

