# Two-reviewer manual validation handoff

The human-validation fields in `s3_annotation.csv` are intentionally blank.

## Who does what

- Reviewer 1 fills every `reviewer1_*` field.
- Reviewer 2 fills every `reviewer2_*` field.
- Both reviewers must assess the same 12 cases independently.
- Do not discuss verdicts until both reviewers have finished.

## Source of truth

Use the paper, reference answer and gold evidence. Do not copy the automatic judge.

For each case:

1. decide complete success with `yes` or `no`;
2. mark citation support as `supported`, `partial` or `unsupported`;
3. mark whether the response contains an unsupported substantive claim;
4. add a short note when the decision is not obvious.

The case-by-case instructions and rendered answers are in:

- `ANNOTATION_GUIDE.md`;
- `data/manual_review/s3_test_sample.md`;
- `data/manual_review/s3_annotation.csv`.

## Agreement analysis

After both reviewers finish:

```bash
python scripts/compute_manual_agreement.py data/manual_review/s3_annotation.csv
```

Save the command output and add the resulting Cohen's kappa values to the report.

## Integrity rule

Do not ask another model to invent the human labels. If a case is unclear, write a
reviewer note and ask the course instructor or group for clarification.
