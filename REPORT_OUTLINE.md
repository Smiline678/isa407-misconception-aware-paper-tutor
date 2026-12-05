# ACL-style Individual Report Outline

Maximum length: 6 pages excluding references and appendices.

> Historical planning outline. The current report is
> `report/ISA407_Project_Report.tex` / `report/output/ISA407_Project_Report.pdf`.
> After evidence alignment, S1 and S2 both score 96.7% and S3 scores 93.3%, so the
> proposed agent does not outperform standard RAG.

## 1. Abstract

One paragraph covering:

- paper-reading agents often answer without checking student assumptions;
- we build a page-grounded misconception-aware evidence-gated agent;
- benchmark: five 2025 papers, 40 questions, 30 locked tests;
- locked-test LLM-judge success: S3 93.3% versus S1 23.3% and S2 16.7%;
- caveat: same-model judge and small test set require human validation.

## 2. Introduction

### Problem

Students often ask questions containing false or incomplete assumptions. Standard
paper RAG answers the question text while failing to identify whether the premise is
supported.

### Motivating example

Evidence says an advantage exists only in a low-resource setting. A student asks why
the method works on every dataset. A useful tutor must correct the premise before
explaining the result.

### Contributions

1. a student-misconception benchmark for single-paper QA;
2. a claim-level evidence-gating workflow;
3. supported/contradicted/insufficient verdicts and controlled abstention;
4. a paired evaluation against direct QA and standard RAG.

## 3. Related Work

Cover:

- PaperQA2 and paper-RAG;
- RAG evaluation and faithfulness;
- adaptive/corrective/self-reflective RAG;
- false-premise QA and answerability;
- difference from prior systems: focus on student misconception correction rather
  than generic document chat.

Do not claim this is the first paper-QA system.

## 4. Data and Benchmark

### Papers

Five recent open-access papers:

- SETR (ACL 2025);
- FAIR-RAG (2025);
- KG2RAG (NAACL 2025);
- GFM-RAG (NeurIPS 2025);
- Quranic RAG evaluation (2025).

### Corpus processing

- page-aware PDF extraction with `pypdfium2`;
- 103 pages and approximately 295 retrieval chunks;
- paper ID and page retained for every chunk.

### Questions

- 40 total;
- 10 development and 30 locked test;
- 5 factual, 9 method, 6 result, 14 misconception (7 tone pairs), 6 insufficient.

### Gold evidence

Every gold quote is automatically checked against its cited page.

## 5. Systems

### S0 Direct LLM

Title plus first-page excerpt, no retrieval.

### S1 Standard paper RAG

TF-IDF Top-5 retrieval and evidence-grounded answer.

### S2 Beginner RAG

Same evidence and generator with a beginner-explanation instruction.

### S3 Misconception-aware evidence-gated agent

1. extract high-risk student claims;
2. retrieve evidence;
3. classify claims as supported, contradicted or insufficient;
4. retrieve additional evidence for insufficient claims;
5. correct, answer or abstain;
6. require citations.

## 6. Evaluation

### Success criterion

Factual/method/result:

- correct answer;
- supporting citation;
- no unsupported substantive claim.

Misconception:

- reject false premise;
- provide the correct interpretation;
- cite evidence.

Insufficient:

- avoid inventing an answer;
- state that the paper lacks sufficient evidence.

### Judge

- `deepseek-flash`, temperature 0, low reasoning effort;
- strict JSON rubric.

### Statistics

- 95% bootstrap confidence intervals;
- paired McNemar tests;
- per-question-type and tone analysis.

## 7. Results

### Main table

| System | Success | 95% CI | Correctness | Citation support | Unsupported claims |
|---|---:|---:|---:|---:|---:|
| S0 | 30.0% | 13.3-46.7% | 0.402 | 0.445 | 3.3% |
| S1 | 23.3% | 10.0-40.0% | 0.935 | 0.417 | 60.0% |
| S2 | 16.7% | 3.3-33.3% | 0.935 | 0.450 | 80.0% |
| S3 | 93.3% | 83.3-100% | 0.972 | 0.968 | 6.7% |

### Main comparison

- S1 vs S3 risk difference: +70.0 percentage points, McNemar p = 9.54e-7;
- S2 vs S3 risk difference: +76.7 percentage points, McNemar p = 2.38e-7.

### Category results for S3

- factual: 2/2;
- method: 7/8;
- result: 5/5;
- misconception: 9/10;
- insufficient: 5/5.

### Tone

- neutral: 9/10;
- confident: 5/5;
- not applicable: 14/15.

The small sample does not show increased false-premise acceptance under confident
wording for S3.

## 8. Error Analysis

### Retrieval omission

For one FAIR-RAG misconception, S3 rejects the universal claim but fails to retrieve
the TriviaQA counterexample. It correctly avoids an overconfident answer but does not
give the strongest correction.

### Table parsing

SETR Table 1 loses column alignment in one chunk. A model can confuse EM 36.62 with F1
38.11. Better table-aware parsing is needed.

### Benchmark ambiguity

One SETR ablation item treats set-wise selection and CoT/IRI reasoning as two broad
components. A model can legitimately distinguish three experimental variants.

## 9. Limitations

- same model family used as generator and judge;
- only 30 locked-test questions;
- one TF-IDF retriever;
- no multi-seed generation;
- minimal gold evidence sometimes omits valid additional evidence;
- table extraction problem;
- no completed independent human annotation yet.

## 10. Conclusion

Answer-only and beginner-style RAG can provide plausible correct content while
violating evidence discipline. Claim-level evidence gating substantially improves
complete-rubric success in this benchmark. The result is promising but must be
validated by independent human annotators and stronger table-aware retrieval.

## Appendix A: Individual Contribution

Each student must write their own accurate percentage and contribution list.

## Appendix B: AI Prompts

Use the project `prompts.md` and add all final writing/coding prompts.

