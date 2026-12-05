# Submission checklist

## Completed

- [x] Benchmark validation: 40 items and all gold quotes match their cited pages.
- [x] Four main systems use the same generator and Top-5 retrieval where applicable.
- [x] Original S1/S2 answers preserved after the evidence-alignment correction.
- [x] All four systems rejudged under the corrected evidence protocol.
- [x] Primary analysis copied to `data/system_runs/test_comparison_evidencefix.json`.
- [x] Strict-prompt ablations run on development data only.
- [x] Current results, limitations and negative result documented in `RESULTS.md`.
- [x] Technical report updated and compiled.
- [x] Final 11-slide presentation rebuilt and visually inspected.
- [x] Submission validation script added.
- [x] Public repository excludes API keys, `.env` files and third-party PDFs.

## Required before group submission

- [ ] Reviewer 1 fills all `reviewer1_*` fields in `s3_annotation.csv`.
- [ ] Reviewer 2 independently fills all `reviewer2_*` fields.
- [ ] Run `python scripts/compute_manual_agreement.py data/manual_review/s3_annotation.csv`.
- [ ] Add the agreement result to the report or appendix.
- [ ] Each student adds an accurate individual contribution statement.
- [ ] Every presenter can explain the evidence-alignment correction and negative result.

## Commands

```bash
python scripts/validate_benchmark.py
python scripts/validate_submission.py
```

The first command validates benchmark structure and gold-quote page alignment. The second
checks final artifact presence, system counts, primary success rates and the strict
development ablation files.

## Submission principle

Do not restore the earlier 23.3% / 16.7% S1/S2 results. Those judgments used a different
evidence set from the generator. The current conclusion is that standard RAG, beginner
RAG and the proposed agent perform similarly, with no evidence-gating advantage.
