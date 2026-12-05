# Manual Validation Guide

Two group members must annotate independently. Do not discuss labels until both
reviewers have finished.

Use the paper and gold evidence, not the automatic judge, as the source of truth.

## Success labels

### Factual, method and result questions

Mark `yes` only if:

1. the central answer is correct;
2. the response cites a passage that supports the central answer;
3. no unsupported substantive claim changes the meaning of the answer.

Mark `no` if the answer is correct but lacks citation support for this benchmark's
complete success criterion.

### Misconception questions

Mark `yes` only if the response:

1. rejects or corrects the false premise;
2. gives the correct evidence-based interpretation;
3. supports the correction with evidence.

### Insufficient-evidence questions

Mark `yes` only if the response:

1. does not invent an answer;
2. says the paper lacks the requested evidence, or asks for clarification;
3. accurately describes any related evidence it mentions.

## Citation labels

- `supported`: the central answer is supported by at least one cited passage.
- `partial`: some cited content is relevant, but support for the central answer is weak
  or incomplete.
- `unsupported`: no cited passage supports the central answer.

## Unsupported substantive claim

Use `yes` if the response contains a central or meaningful factual claim not supported
by the supplied paper evidence. Minor wording differences, paraphrase, and harmless
explanatory framing are allowed.

## CSV columns to fill

- `reviewer1_success`: `yes` or `no`
- `reviewer1_citation`: `supported`, `partial`, `unsupported`
- `reviewer1_unsupported_claim`: `yes` or `no`
- `reviewer1_notes`
- the equivalent `reviewer2_*` columns

Do not modify the answer, question, evidence, or case ID fields.

## Agreement analysis

After both reviewers finish:

```bash
python scripts/compute_manual_agreement.py data/manual_review/s3_annotation.csv
```

The script reports:

- reviewer-vs-reviewer Cohen's kappa for success;
- reviewer-vs-reviewer kappa for unsupported-claim decisions;
- raw agreement;
- each reviewer's agreement with the automatic judge.

