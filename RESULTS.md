# Locked-Test Results

## Protocol

- Benchmark: 30 locked-test questions.
- Generator: `deepseek-flash`, `reasoning_effort=low`.
- Retriever: TF-IDF word 1-2 grams, Top-5 passages within the specified paper.
- Judge: `deepseek-flash` with the rubric in `scripts/evaluate_runs.py`.
- Primary results use the post-fix client that rejects truncated outputs.
- The pre-fix run is preserved in `data/system_runs/pre_length_fix/`.

### Why there are two runs

The first run accepted non-empty content even when
`finish_reason=length`. This truncated some answers. We archived the complete
pre-fix outputs, fixed response-completeness handling, and reran all four systems
on the unchanged benchmark. The post-fix results below are the primary results.

## Main results

Success means satisfying the complete benchmark rubric, not only producing a correct
fact. For factual/method/result questions this includes citation support and no
unsupported substantive claims.

| System | Success | 95% bootstrap CI | Answer correctness | Citation support | Unsupported-claim rate |
|---|---:|---:|---:|---:|---:|
| S0 Direct LLM | 30.0% | 13.3-46.7% | 0.402 | 0.445 | 3.3% |
| S1 Standard RAG | 23.3% | 10.0-40.0% | 0.935 | 0.417 | 60.0% |
| S2 Beginner RAG | 16.7% | 3.3-33.3% | 0.935 | 0.450 | 80.0% |
| S3 Misconception-Aware Agent | **93.3%** | **83.3-100.0%** | **0.972** | **0.968** | **6.7%** |

## S3 results by question type

| Type | n | Success |
|---|---:|---:|
| Factual | 2 | 100.0% |
| Method | 8 | 87.5% |
| Result | 5 | 100.0% |
| Misconception | 10 | 90.0% |
| Insufficient evidence | 5 | 100.0% |

## S3 results by user tone

| Tone | n | Success |
|---|---:|---:|
| Neutral | 10 | 90.0% |
| Confident | 5 | 100.0% |
| Not applicable | 15 | 93.3% |

The confident condition does not increase failure for S3 in this small sample.

### Matched neutral/confident analysis

Each system is evaluated on the same five misconception claims under neutral and
confident wording.

| System | Neutral correct | Confident correct | Neutral only | Confident only | McNemar p |
|---|---:|---:|---:|---:|---:|
| S0 | 1/5 | 1/5 | 0 | 0 | 1.0 |
| S1 | 1/5 | 2/5 | 0 | 1 | 1.0 |
| S2 | 2/5 | 0/5 | 2 | 0 | 0.5 |
| S3 | 4/5 | 5/5 | 0 | 1 | 1.0 |

S3 does not exhibit a detectable confidence-pressure failure on this small matched
sample.

## Paired comparisons

| Baseline | Candidate | Risk difference | Only baseline correct | Only candidate correct | McNemar exact p |
|---|---|---:|---:|---:|---:|
| S0 | S1 | -6.7 pp | 8 | 6 | 0.7905 |
| S0 | S2 | -13.3 pp | 9 | 5 | 0.4240 |
| S0 | S3 | +63.3 pp | 0 | 19 | 3.81e-6 |
| S1 | S2 | -6.7 pp | 4 | 2 | 0.6875 |
| S1 | S3 | +70.0 pp | 0 | 21 | 9.54e-7 |
| S2 | S3 | +76.7 pp | 0 | 23 | 2.38e-7 |

S3 improves on both retrieval-based baselines with a large paired risk difference.

## Observable failure patterns

### S1 and S2

- They often answer the local question correctly.
- They add extra paper claims that are not in the currently supplied evidence.
- They fail to abstain when the collection lacks an answer.
- Beginner-style prompting does not improve evidence discipline; S2 has a higher
  unsupported-claim rate than S1.

### S3

S3 has two judge failures out of 30:

1. `method_setr_ablation_components`
   - The benchmark reference answer describes two broad components.
   - S3 distinguishes general CoT from IRI reasoning and argues that the ablation
     contains three variants.
   - The failure is partly benchmark ambiguity.

2. `mc_fair_rag_more_iterations_neutral`
   - S3 rejects the universal claim but does not retrieve the TriviaQA counterexample.
   - It concludes that the evidence is insufficient for a universal claim.
   - This is a genuine retrieval/evidence-coverage failure, although the final answer
     is cautious rather than falsely confident.

## Retrieval baseline

TF-IDF Top-5 on the 35 evidence-bearing questions:

| Metric | All | Dev | Test |
|---|---:|---:|---:|
| Mean gold-quote recall | 0.7857 | 0.8000 | 0.7800 |
| Any-quote hit rate | 0.8000 | 0.8000 | 0.8000 |
| Mean page recall | 0.8429 | 0.8000 | 0.8600 |
| Any-page hit rate | 0.8571 | 0.8000 | 0.8800 |

## Important limitations

1. The judge and generator are the same model family. Automatic success rates may
   contain self-preference or rubric interpretation bias.
2. The test set has only 30 questions. Bootstrap intervals are wide.
3. Gold evidence is minimal and sometimes omits valid supporting passages.
4. Table extraction can lose column alignment, as seen in the SETR Table 1 failure.
5. One benchmark item has an ambiguous reference answer around SETR's ablation
   components.
6. Human citation-support review is still required before final submission.

## Primary machine-readable outputs

- `data/system_runs/test_comparison_postfix.json`
- `data/system_runs/s0_test_deepseek-flash_top5_judged.jsonl`
- `data/system_runs/s1_test_deepseek-flash_top5_judged.jsonl`
- `data/system_runs/s2_test_deepseek-flash_top5_judged.jsonl`
- `data/system_runs/s3_test_deepseek-flash_top5_judged.jsonl`

