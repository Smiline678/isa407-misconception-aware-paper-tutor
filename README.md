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
- strict answer-control ablations for the RAG prompts:
  - S1-strict;
  - S2-strict (plain language with a hard evidence-only constraint);
- evaluation script using a strict rubric judge.
- DeepSeek-based locked-test experiment with post-fix output verification.
- an 11-slide group presentation with editable charts and speaker notes;
- a compiled group technical-report draft based on the locked-test results.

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
python scripts/run_systems.py \
  --split dev --systems s1_strict,s2_strict --top-k 5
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
| S0 Direct LLM | 33.3% |
| S1 Standard RAG | 96.7% |
| S2 Beginner RAG | 96.7% |
| S3 Misconception-Aware Agent | 93.3% |

The current results use an evidence-aligned judge. S1 and S2 have identical
pass/fail outcomes and are one question better than S3, so the earlier apparent
S3 advantage is withdrawn. See `RESULTS.md` for the evidence-alignment fix,
confidence intervals, paired McNemar tests, per-category results and limitations.

## Project deliverables

- Presentation:
  `presentation/output/ISA407_Group_Project_Slides_final.pptx`
- Report source:
  `report/ISA407_Project_Report.tex`
- Compiled report:
  `report/output/ISA407_Project_Report.pdf`
- Locked-test analysis:
  `RESULTS.md` and `data/system_runs/test_comparison_evidencefix.json`

The presentation and report state the same primary result and retain the main
limitations: 30 locked-test questions, a shared model family for generation and
judging, and incomplete human annotation.

## Judge generated responses

```bash
python scripts/evaluate_runs.py data/system_runs/s1_test_MODEL_top5.jsonl
```

The judge applies answer correctness, citation support, unsupported claims,
misconception correction and appropriate abstention.

For retained historical files, write the corrected rejudgment to a new suffix:

```bash
python scripts/evaluate_runs.py \
  data/system_runs/s1_test_deepseek-flash_top5.jsonl \
  --output-suffix _evidencefix
```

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

